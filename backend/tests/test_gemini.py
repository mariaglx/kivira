# Tentativas e modelo reserva do gemini_service, com o cliente do Gemini falso.
# Rodar de dentro de backend/: python -m unittest discover tests
import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from fastapi import HTTPException
from google.genai.errors import APIError

from schemas.ia_geracao import GerarQuestoesSchema
from services import gemini_service

RESPOSTA_OK = SimpleNamespace(text='{"questoes": [{"texto_questao": "1 + 1", "resposta_certa": "2"}]}')


def erro_gemini(codigo):
    return APIError(codigo, {"error": {"code": codigo, "message": "erro de teste", "status": "X"}})


class TestTentativasGemini(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.gerar = AsyncMock()
        cliente = SimpleNamespace(aio=SimpleNamespace(models=SimpleNamespace(generate_content=self.gerar)))
        for alvo in (
            patch.object(gemini_service, "_obter_client", return_value=cliente),
            patch.object(gemini_service, "GEMINI_MODEL", "principal"),
            patch.object(gemini_service, "GEMINI_MODELO_RESERVA", "reserva"),
            patch.object(gemini_service.asyncio, "sleep", new=AsyncMock()),
        ):
            alvo.start()
            self.addCleanup(alvo.stop)
        self.dados = GerarQuestoesSchema(turma_id=1, disciplina="Matemática", titulo="Soma", quantidade_total=1)

    def modelos_chamados(self):
        return [chamada.kwargs["model"] for chamada in self.gerar.await_args_list]

    async def test_503_tenta_de_novo_no_mesmo_modelo(self):
        self.gerar.side_effect = [erro_gemini(503), RESPOSTA_OK]
        questoes = await gemini_service.gerar_questoes_com_ia(self.dados, "2º ano")
        self.assertEqual(questoes[0].resposta_certa, "2")
        self.assertEqual(self.modelos_chamados(), ["principal", "principal"])

    async def test_504_vai_direto_pro_reserva(self):
        self.gerar.side_effect = [erro_gemini(504), RESPOSTA_OK]
        await gemini_service.gerar_questoes_com_ia(self.dados, "2º ano")
        self.assertEqual(self.modelos_chamados(), ["principal", "reserva"])

    async def test_tudo_sobrecarregado_avisa_o_professor(self):
        self.gerar.side_effect = erro_gemini(503)
        with self.assertRaises(HTTPException) as ctx:
            await gemini_service.gerar_questoes_com_ia(self.dados, "2º ano")
        self.assertEqual(ctx.exception.status_code, 503)
        self.assertIn("sobrecarregada", ctx.exception.detail)
        self.assertEqual(self.modelos_chamados(), ["principal", "principal", "reserva", "reserva"])

    async def test_chave_invalida_nao_tenta_de_novo(self):
        self.gerar.side_effect = erro_gemini(400)
        with self.assertRaises(HTTPException) as ctx:
            await gemini_service.gerar_questoes_com_ia(self.dados, "2º ano")
        self.assertIn("mal configurada", ctx.exception.detail)
        self.assertEqual(self.modelos_chamados(), ["principal"])

    async def test_sem_reserva_usa_so_o_principal(self):
        self.gerar.side_effect = erro_gemini(504)
        with patch.object(gemini_service, "GEMINI_MODELO_RESERVA", ""):
            with self.assertRaises(HTTPException):
                await gemini_service.gerar_questoes_com_ia(self.dados, "2º ano")
        self.assertEqual(self.modelos_chamados(), ["principal"])


if __name__ == "__main__":
    unittest.main()
