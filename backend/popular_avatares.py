# Preenche a tabela `avatar` num banco novo (ex.: banco local de desenvolvimento)
# com uma linha por imagem de frontend/public/avatares/.
#
# Em produção a tabela foi preenchida direto no banco, sem script; este arquivo
# existe pra quem roda o projeto do zero. As categorias abaixo são uma divisão
# feita pra desenvolvimento e podem não bater com as do banco de produção.
#
# Uso (de dentro de backend/, com o venv ativado e o .env configurado):
#   python popular_avatares.py
#
# Pode rodar mais de uma vez: arquivos que já estão na tabela são ignorados.

from pathlib import Path

from database import sessao_local

# Importar os models registra as tabelas e resolve os relationships de Avatar
from models import usuario, professor, aluno, avatar  # noqa: F401
from models.avatar import Avatar

PASTA_AVATARES = Path(__file__).resolve().parent.parent / "frontend" / "public" / "avatares"

PERSONAGENS = {"fada", "cavaleiro"}
ANIMAIS = {
    "basset", "beagle", "bisao", "cabritinho", "cachorro", "capivara", "caracol",
    "cervo", "coelho", "coruja", "crocodilo", "esquilo", "gato-marsupial", "geneta",
    "grifo", "hamster", "lontra", "lontrinha", "ovelha", "pangolim", "peixe-boi",
    "peixinho", "raposa", "sapo", "suricato", "tatuzinho", "tucano", "urso", "urso-mel",
}


def categoria_do_arquivo(nome_base):
    if nome_base in PERSONAGENS:
        return "personagens"
    if nome_base in ANIMAIS:
        return "animais"
    return "objetos"


def main():
    session = sessao_local()
    try:
        ja_cadastrados = {a.arquivo for a in session.query(Avatar).all()}
        novos = 0
        for imagem in sorted(PASTA_AVATARES.glob("*.png")):
            if imagem.name in ja_cadastrados:
                continue
            nome = imagem.stem.replace("-", " ").capitalize()
            session.add(Avatar(nome=nome, arquivo=imagem.name, categoria=categoria_do_arquivo(imagem.stem)))
            novos += 1
        session.commit()
        print(f"{novos} avatares adicionados ({len(ja_cadastrados)} já existiam).")
    finally:
        session.close()


if __name__ == "__main__":
    main()
