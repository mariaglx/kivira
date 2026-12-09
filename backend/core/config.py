import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "fallback_chave_segura_desenvolvimento")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
# Quanto tempo o login dura, por perfil. Aluno tem prazo menor porque usa
# computador compartilhado da escola: cobre um turno de aula.
PROFESSOR_TOKEN_EXPIRE_MINUTES = int(os.getenv("PROFESSOR_TOKEN_EXPIRE_MINUTES", 60 * 24))
ALUNO_TOKEN_EXPIRE_MINUTES = int(os.getenv("ALUNO_TOKEN_EXPIRE_MINUTES", 60 * 4))

# APP_ENV controla qual banco a aplicação usa: "test" (padrão) ou "production".
# Os dois podem conviver no mesmo .env — só troca o APP_ENV pra apontar pra um ou outro.
APP_ENV = os.getenv("APP_ENV", "production")
DATABASE_URL_TEST = os.getenv("DATABASE_URL_TEST", os.getenv("DATABASE_URL", ""))
DATABASE_URL_PROD = os.getenv("DATABASE_URL_PROD", "")
DATABASE_URL = DATABASE_URL_PROD if APP_ENV == "production" else DATABASE_URL_TEST

# Servidor Ollama local usado para gerar questões via LLM (llama3)
OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
OLLAMA_TIMEOUT_SEG = int(os.getenv("OLLAMA_TIMEOUT_SEG", 60))

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # API do Gemini, usada para gerar questões via LLM
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-flash-latest")
GEMINI_TIMEOUT_SEG = int(os.getenv("GEMINI_TIMEOUT_SEG", 60))
# Modelo usado quando o principal está sobrecarregado (503/504 do Google).
# Deixe vazio no .env para não usar reserva.
GEMINI_MODELO_RESERVA = os.getenv("GEMINI_MODELO_RESERVA", "gemini-3.5-flash-lite")

# API do Pixabay, usada para buscar imagens na criação de atividade
API_PIXABAY_URL = os.getenv("API_PIXABAY_URL", "https://pixabay.com/api/")
API_PIXABAY_KEY = os.getenv("API_PIXABAY_KEY")

# Cloudinary, usado para armazenar as imagens que o professor envia do próprio
# computador na criação de atividade (upload local, alternativa ao Pixabay)
CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY")
CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET")