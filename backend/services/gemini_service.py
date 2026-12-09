# Camada de serviço responsável por conversar com a API do Gemini para gerar
# pares (pergunta, resposta) de atividades. Substitui o Ollama em produção —
# o Render não permite rodar um servidor Ollama local (precisa de um processo
# expondo a porta 11434) — ver services/ollama_service.py, mantido para uso
# em desenvolvimento local.

import asyncio
import json
import logging
import httpx
from google import genai
from google.genai import types
from google.genai.errors import APIError, UnknownApiResponseError
from fastapi import HTTPException
from core.config import GEMINI_API_KEY, GEMINI_MODEL, GEMINI_MODELO_RESERVA, GEMINI_TIMEOUT_SEG
from schemas.ia_geracao import GerarQuestoesSchema, PerguntaRespostaIA, RespostaGeminiSchema

logger = logging.getLogger(__name__)

# Erros em que o problema é do lado do Google (modelo lotado, demorou demais)
# e não da nossa chave ou do pedido: vale tentar de novo ou trocar de modelo.
CODIGOS_SOBRECARGA = (500, 503, 504)
TENTATIVAS_POR_MODELO = 2
ESPERA_ENTRE_TENTATIVAS_SEG = 2

_client: genai.Client | None = None


def _obter_client() -> genai.Client:
    global _client
    if _client is None:
        if not GEMINI_API_KEY:
            raise HTTPException(status_code=503, detail="GEMINI_API_KEY não configurada no servidor.")
        _client = genai.Client(
            api_key=GEMINI_API_KEY,
            http_options=types.HttpOptions(timeout=GEMINI_TIMEOUT_SEG * 1000),
        )
    return _client


def montar_prompt_sistema() -> str:
    return (
        "Você é um assistente pedagógico que cria pares de pergunta e resposta "
        "para uma atividade escolar no estilo do sistema LÜK, para crianças.\n"
        "Regras obrigatórias:\n"
        "1. Responda APENAS com um JSON válido, sem markdown, sem texto antes ou depois.\n"
        "2. O JSON deve ter exatamente este formato: "
        '{"questoes": [{"texto_questao": "...", "resposta_certa": "..."}]}\n'
        "3. Cada resposta_certa deve ser curta (uma palavra ou frase curta), "
        "adequada para um bloco de tabuleiro.\n"
        "4. Nunca repita uma pergunta ou resposta já usada no contexto enviado.\n"
        "5. Gere exatamente a quantidade de pares solicitada, nem mais nem menos."
    )


def montar_prompt_usuario(dados: GerarQuestoesSchema, serie_ano: str, quantidade_faltante: int) -> str:
    linhas = [
        f"Série/ano dos alunos: {serie_ano}",
        f"Disciplina: {dados.disciplina}",
        f"Título da atividade: {dados.titulo}",
        f"Dificuldade: {dados.dificuldade}",
    ]
    if dados.descricao:
        linhas.append(f"Instrução adicional do professor: {dados.descricao}")

    if dados.questoes_existentes:
        linhas.append("\nQuestões já criadas manualmente pelo professor (siga o mesmo padrão e tema):")
        for questao in dados.questoes_existentes:
            linhas.append(f"- Pergunta: {questao.texto_questao} | Resposta: {questao.resposta_certa}")

    linhas.append(f"\nGere exatamente {quantidade_faltante} novos pares de pergunta e resposta.")
    return "\n".join(linhas)


def extrair_json_da_resposta(texto_resposta: str) -> dict:
    texto = texto_resposta.strip()

    # O response_mime_type="application/json" evita isso na maioria dos casos,
    # mas mantém o mesmo fallback do ollama_service por segurança.
    if texto.startswith("```"):
        texto = texto.strip("`")
        if texto.lower().startswith("json"):
            texto = texto[4:]
        texto = texto.strip()

    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=502,
            detail="A IA retornou uma resposta em formato inválido. Tente novamente.",
        )


def _modelos_em_ordem() -> list[str]:
    modelos = [GEMINI_MODEL]
    if GEMINI_MODELO_RESERVA and GEMINI_MODELO_RESERVA != GEMINI_MODEL:
        modelos.append(GEMINI_MODELO_RESERVA)
    return modelos


async def _gerar_com_reserva(client: genai.Client, contents: str, config: types.GenerateContentConfig):
    # Tenta o modelo principal e, se o Google disser que ele está sobrecarregado,
    # tenta de novo e depois passa para o modelo reserva.
    for modelo in _modelos_em_ordem():
        for tentativa in range(1, TENTATIVAS_POR_MODELO + 1):
            try:
                return await client.aio.models.generate_content(model=modelo, contents=contents, config=config)
            except httpx.HTTPError:
                # Falha de rede/timeout ao tentar alcançar a API do Gemini (não chega
                # a virar APIError porque nem retorna uma resposta HTTP completa).
                raise HTTPException(status_code=503, detail="Não foi possível conectar à API do Gemini. Tente novamente.")
            except APIError as erro:
                logger.error("Gemini APIError %s (%s, tentativa %s): %s", erro.code, modelo, tentativa, erro.message)
                if erro.code == 429:
                    raise HTTPException(status_code=429, detail="Limite de uso da IA atingido. Aguarde um minuto e tente de novo.")
                if erro.code in (400, 401, 403, 404):
                    raise HTTPException(status_code=503, detail="A IA está mal configurada no servidor (chave ou modelo do Gemini inválidos).")
                if erro.code not in CODIGOS_SOBRECARGA:
                    raise HTTPException(status_code=502, detail="O Gemini retornou um erro ao gerar as questões.")
                # 504 já gastou o prazo inteiro esperando: insistir no mesmo
                # modelo só deixaria o professor esperando mais. Vai pro próximo.
                if erro.code == 504:
                    break
                if tentativa < TENTATIVAS_POR_MODELO:
                    await asyncio.sleep(ESPERA_ENTRE_TENTATIVAS_SEG)
            except UnknownApiResponseError:
                raise HTTPException(status_code=502, detail="O Gemini retornou um erro ao gerar as questões.")

    raise HTTPException(
        status_code=503,
        detail="A IA do Google está sobrecarregada agora. Espere alguns minutos e tente de novo.",
    )


async def gerar_questoes_com_ia(dados: GerarQuestoesSchema, serie_ano: str) -> list[PerguntaRespostaIA]:
    quantidade_faltante = dados.quantidade_total - len(dados.questoes_existentes)
    if quantidade_faltante <= 0:
        return []

    client = _obter_client()
    config = types.GenerateContentConfig(
        system_instruction=montar_prompt_sistema(),
        response_mime_type="application/json",
        response_schema=RespostaGeminiSchema,  # garante {"questoes": [...]} no formato certo
        # Não usamos tools/function calling aqui — desliga o AFC pra evitar o
        # warning "Direct use of automatic function calling (AFC) in
        # AsyncModels.generate_content is not recommended" que o SDK loga por
        # padrão em toda chamada a generate_content.
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )

    resposta = await _gerar_com_reserva(client, montar_prompt_usuario(dados, serie_ano, quantidade_faltante), config)
    dados_json = extrair_json_da_resposta(resposta.text or "")

    questoes_brutas = dados_json.get("questoes", [])
    if not isinstance(questoes_brutas, list) or not questoes_brutas:
        raise HTTPException(status_code=502, detail="A IA não retornou nenhuma questão válida.")

    questoes_geradas = []
    for item in questoes_brutas[:quantidade_faltante]:
        texto_questao = str(item.get("texto_questao", "")).strip()
        resposta_certa = str(item.get("resposta_certa", "")).strip()
        if texto_questao and resposta_certa:
            questoes_geradas.append(
                PerguntaRespostaIA(texto_questao=texto_questao, resposta_certa=resposta_certa)
            )

    if not questoes_geradas:
        raise HTTPException(status_code=502, detail="A IA não retornou nenhuma questão válida.")

    return questoes_geradas
