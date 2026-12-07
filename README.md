<div align="center">

  <img src="./frontend/public/assets/logo.svg" alt="Logo Kivira" width="220" />

  <p align="center">
    <strong>Plataforma educacional gamificada com mecanismo de revelação progressiva</strong>
  </p>

  <p align="center">
    Trabalho de Conclusão de Curso (TCC) de <strong>Ciência da Computação</strong> na Unoesc.
  </p>

  <p align="center">
    <a href="https://kivira.vercel.app"><strong>Acessar a demo: kivira.vercel.app</strong></a>
  </p>

  <p align="center">
    <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React" />
    <img src="https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi" alt="FastAPI" />
    <img src="https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white" alt="Tailwind CSS" />
    <img src="https://img.shields.io/badge/MySQL-005C84?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL" />
  </p>

</div>

---

## Telas

<p align="center">
  <img src="./docs/prints/kivira-jogo.gif" alt="Aluno arrasta as peças para o tabuleiro, vira o tabuleiro, corrige as duas peças erradas e conclui a atividade" width="800" />
</p>

<p align="center"><em>Aluno monta o tabuleiro arrastando as peças, vira, corrige as duas peças erradas e conclui a atividade.</em></p>

### Aluno

| Entrada pela senha de emojis | Trilha de atividades |
| :---: | :---: |
| <img src="./docs/prints/02-login-emoji.png" alt="Tela de login do aluno com a grade de emojis" width="420" /> | <img src="./docs/prints/03-trilha.png" alt="Trilha do aluno com uma atividade concluída e a próxima liberada" width="420" /> |

| Tabuleiro em andamento | Tabuleiro virado |
| :---: | :---: |
| <img src="./docs/prints/04-tabuleiro.png" alt="Tabuleiro com metade das peças encaixadas" width="420" /> | <img src="./docs/prints/05-tabuleiro-virado.png" alt="Tabuleiro virado mostrando a imagem, com duas peças erradas marcadas em coral" width="420" /> |

### Professor

| Painel | Criação de atividade |
| :---: | :---: |
| <img src="./docs/prints/06-painel-professor.png" alt="Painel do professor com contadores e lista de turmas" width="420" /> | <img src="./docs/prints/07-criar-atividade.png" alt="Formulário de criação de atividade com as questões" width="420" /> |

| Relatório da turma | Página inicial |
| :---: | :---: |
| <img src="./docs/prints/08-relatorio-turma.png" alt="Relatório da turma com indicadores e questões que mais erram" width="420" /> | <img src="./docs/prints/01-inicio.png" alt="Página inicial com o campo do código da turma" width="420" /> |

<sub>Prints feitos com dados fictícios, rodando o projeto localmente.</sub>

---

## Sobre o projeto

O Kivira é uma plataforma web para atividades pedagógicas com crianças, baseada no sistema LÜK: o aluno associa perguntas e respostas arrastando peças para um tabuleiro e, ao conferir, as peças viram e mostram se acertou.

A plataforma tem três perfis:

- **Professor:** cria turmas e atividades, acompanha relatórios por turma, por aluno e por atividade.
- **Aluno:** entra com o código da turma, o nome de usuário e uma senha de emojis; joga as atividades, ganha XP, sobe de nível, desbloqueia avatares e conquistas.
- **Administrador:** gerencia usuários, consulta os logs de auditoria e os resultados dos questionários de feedback; usa as telas do professor vendo todas as turmas e atividades, e pode abrir a conta de um aluno ou professor em modo só leitura ("ver como").

**Deploy:** front-end na Vercel, back-end no Render, banco MySQL no Aiven.

---

## Funcionalidades

### Autenticação e acesso
- Login do professor por e-mail e senha (JWT); senhas com bcrypt.
- Login do aluno em três passos: código da turma, nome de usuário e senha de emojis (definida no primeiro acesso).
- Controle de acesso por papel (RBAC): rotas de turma, questão e administração só aceitam professor ou admin; checagem de dono antes de editar turma ou atividade.
- 2FA obrigatório (TOTP) para administradores, com bloqueio após 5 códigos errados e proteção contra reuso de código.
- Logs de auditoria com IP e navegador de cada ação registrada.
- Contas e turmas não são apagadas, só desativadas.

### Professor
- Painel com contadores de turmas, atividades e alunos.
- Cadastro e edição de turmas, com código de acesso para os alunos.
- Criação e edição de atividades: questões e respostas em texto ou imagem (busca no Pixabay ou upload próprio, armazenado no Cloudinary).
- Geração de questões com IA (Gemini) para preencher as casas vazias do tabuleiro.
- Relatórios por turma, por aluno e por atividade.

### Aluno
- Tabuleiro com drag and drop e seleção por clique, animação 3D de virada das peças (`flipInY`).
- XP, níveis, conquistas e avatares desbloqueados por nível.
- Histórico de atividades jogadas.

### Acessibilidade
- Interface construída seguindo os critérios WCAG AA: contraste das combinações de cor, foco visível e mensagens de erro com `role="alert"` para leitores de tela.

---

## Identidade visual

A interface foi desenhada visando acessibilidade, contraste suave e engajamento visual. O design system completo (tokens, classes de componentes e regras de responsividade) está em [`frontend/DESIGN_SYSTEM.md`](./frontend/DESIGN_SYSTEM.md).

| Paleta | Cor Hex | Uso Principal |
| :--- | :--- | :--- |
| ![](https://img.shields.io/badge/CORAL-%23eb7561?style=for-the-badge&labelColor=eb7561&color=eb7561) | `#eb7561` | Botões de ação primária, destaques e call-to-actions |
| ![](https://img.shields.io/badge/AZUL%20PETRÓLEO-%23214a5a?style=for-the-badge&labelColor=214a5a&color=214a5a) | `#214a5a` | Sidebar, títulos principais, contrastes e textos |
| ![](https://img.shields.io/badge/BEGE-%23f5e6d3?style=for-the-badge&labelColor=f5e6d3&color=f5e6d3) | `#f5e6d3` | Fundo geral da aplicação e superfícies suaves |
| ![](https://img.shields.io/badge/LARANJA-%23eeb37f?style=for-the-badge&labelColor=eeb37f&color=eeb37f) | `#eeb37f` | Badges, indicadores e elementos secundários |

---

## Tecnologias

### Front-end
- React 19 + Vite
- Tailwind CSS v4 + daisyUI
- React Router
- Animate.css (animações do tabuleiro e feedback visual)
- Recharts (gráficos dos relatórios)
- Vitest (testes)

### Back-end
- FastAPI (Python 3.12)
- SQLAlchemy + PyMySQL
- python-jose (JWT) e bcrypt
- pyotp e segno (2FA/TOTP e QR code)
- google-genai (Gemini)
- Cloudinary e API do Pixabay (imagens)
- unittest + TestClient do FastAPI (testes)

### Banco de dados
- MySQL 8.4, hospedado no Aiven

---

## Resultados da validação

A plataforma foi validada com **22 professores** e **39 estudantes**:

- **97,4% dos estudantes** (38 de 39) jogaram as atividades sozinhos, sem ajuda.
- Os professores deram **média 4,9 de 5** para a facilidade de uso.

---

## Testes

**Back-end:** 49 testes com `unittest` e o `TestClient` do FastAPI, rodando em SQLite em memória (não tocam no banco real). Cobrem:

| Arquivo | O que testa |
| :--- | :--- |
| `test_auth.py` | Login do professor e do aluno |
| `test_rbac.py` | 2FA do admin, promoção a admin, modo "ver como" e o que cada papel não pode acessar |
| `test_auditoria.py` | Registro de login com IP, tentativas que falham e tela de logs do admin |
| `test_conquistas.py` | Regras de cada conquista e corte por nível |
| `test_feedback.py` | Resumo dos questionários de feedback |
| `test_nivel.py` | Curva de XP por nível e desbloqueio de avatar |
| `test_relatorio.py` | Relatório da atividade |

**Front-end:** 35 testes com Vitest (cliente da API, utilitários de turma, XP, auditoria e exportação de imagem).

Os dois conjuntos rodam no GitHub Actions a cada pull request (`.github/workflows/ci.yml`), junto com o lint e o build do front-end.

```bash
# back-end (de dentro de backend/, com o venv ativado)
python -m unittest discover tests
```

```bash
# front-end (de dentro de frontend/)
npm test
```

---

## Estrutura do projeto

```
kivira/
├── frontend/src/
│   ├── pages/         # telas, separadas por área: auth/, professor/, aluno/, admin/, jogo/
│   ├── controllers/   # hooks customizados com o estado e a lógica de cada tela (ex.: useJogo, useCriarAtividade)
│   ├── components/    # componentes de interface: ui/ (Button, Input, Avatar...), layout do painel e componentes por área
│   ├── services/      # api.js (único ponto de chamada ao back-end), sessao.js (token no localStorage)
│   └── utils/         # funções auxiliares sem React: curva de XP, leitura da lista de alunos, grade do mosaico, textos da auditoria
│
└── backend/
    ├── main.py        # cria o app FastAPI, configura CORS e registra as rotas
    ├── routes/        # endpoints, um arquivo por entidade (turma, atividade, aluno, auth...)
    ├── models/        # tabelas do banco (SQLAlchemy)
    ├── schemas/       # validação de entrada e saída (Pydantic)
    ├── services/      # integrações externas (Gemini, Pixabay, Cloudinary) e regras compartilhadas (jogo, relatórios, auditoria, 2FA)
    ├── core/          # config.py (variáveis de ambiente) e rbac.py (controle de acesso por papel)
    └── tests/         # testes com unittest em SQLite em memória
```

Os testes do front-end (Vitest) ficam ao lado do código que testam, como `utils/xp.test.js` e `services/api.test.js`.

---

## Como executar localmente

### Pré-requisitos
- Node.js 22 (versão usada no CI)
- Python 3.12
- MySQL 8
- Git

### 1. Clonar o repositório

```bash
git clone https://github.com/mariaglx/kivira.git
cd kivira
```

### 2. Back-end

```bash
cd backend
python -m venv venv
source venv/bin/activate   # no Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Edite o `backend/.env`. Variáveis lidas pelo código (`backend/core/config.py`):

| Variável | Obrigatória | Para que serve |
| :--- | :--- | :--- |
| `APP_ENV` | sim | `test` usa `DATABASE_URL_TEST`; `production` usa `DATABASE_URL_PROD`. Se ficar vazia, o código assume `production` |
| `DATABASE_URL_TEST` / `DATABASE_URL_PROD` | sim | URL do MySQL, no formato `mysql+pymysql://usuario:senha@host:3306/banco` |
| `SECRET_KEY` | em produção | Chave de assinatura dos tokens JWT. Sem ela, o código usa uma chave fixa de desenvolvimento |
| `ALGORITHM` | não | Algoritmo do JWT (padrão `HS256`) |
| `PROFESSOR_TOKEN_EXPIRE_MINUTES` | não | Validade do login do professor (padrão 1440 = 24 h) |
| `ALUNO_TOKEN_EXPIRE_MINUTES` | não | Validade do login do aluno (padrão 240 = 4 h) |
| `GEMINI_API_KEY` | para gerar questões com IA | Chave da API do Gemini |
| `GEMINI_MODEL` / `GEMINI_TIMEOUT_SEG` | não | Modelo e tempo limite da chamada (padrão 60 s) |
| `API_PIXABAY_KEY` | para buscar imagens | Chave da API do Pixabay (`API_PIXABAY_URL` já tem valor padrão) |
| `CLOUDINARY_CLOUD_NAME` / `CLOUDINARY_API_KEY` / `CLOUDINARY_API_SECRET` | para upload de imagens | Conta do Cloudinary |

As variáveis `OLLAMA_*` do `.env.example` não são usadas (ver [Autoria](#autoria)).

Crie as tabelas no banco vazio (o script aceita a URL como argumento):

```bash
python criar_schema_producao.py "mysql+pymysql://usuario:senha@localhost:3306/kivira"
```

Preencha a tabela `avatar` (uma linha por imagem de `frontend/public/avatares/`). É dela que sai a lista de personagens que alunos e professores escolhem:

```bash
python popular_avatares.py
```

Suba a API:

```bash
uvicorn main:app --reload
```

A API fica em `http://127.0.0.1:8000` e a documentação interativa (Swagger) em `http://127.0.0.1:8000/docs`.

### 3. Front-end

Em outro terminal, a partir da raiz do repositório:

```bash
cd frontend
npm install
cp .env.example .env
```

No `frontend/.env`, `VITE_API_URL` aponta para a API. Se não for definida, o front usa `http://127.0.0.1:8000`.

```bash
npm run dev
```

O front abre em `http://localhost:5173` (porta já liberada no CORS do back-end).

### Rodar os dois juntos

Da raiz do repositório, depois de instalar as dependências dos dois lados (com o venv do back-end ativado):

```bash
npm install
npm run dev
```

---

## Autoria

TCC desenvolvido em dupla por **Maria Isabel Wirth Marafon** ([@mariaglx](https://github.com/mariaglx)) e **Vinícius Andrei Wille** ([@Wyllye](https://github.com/Wyllye)), com orientação de Franciele Carla Petry.

### Minha parte
- Design system nas versões professor e aluno (tokens, componentes, regras de responsividade)
- Front-end em React + Vite com Tailwind e daisyUI, incluindo a arquitetura de pastas: `pages/` (telas), `controllers/` (hooks com a lógica de cada tela), `components/` (componentes de interface), `services/` (chamadas à API e sessão) e `utils/` (funções auxiliares sem React, como a curva de XP). Detalhes em [Estrutura do projeto](#estrutura-do-projeto)
- Tabuleiro do aluno com drag and drop e animação 3D
- Criação e edição de atividades
- Login e cadastro
- Painel do professor
- RBAC, logs de auditoria e 2FA/TOTP do administrador
- Integração com o Gemini no back-end FastAPI para gerar questões. Antes avaliei o Llama 3.2 rodando via Ollama, mas descartei: o plano gratuito do Render não tinha processamento suficiente para o modelo
- Deploy (Vercel, Render e Aiven)
- Modelagem inicial do banco de dados
- Testes automatizados do back-end e do front-end, e o CI no GitHub Actions (lint, testes e build a cada pull request)
- Acessibilidade seguindo WCAG AA

### Parte do Vinícius
As partes não listadas acima foram desenvolvidas pelo Vinícius.

### Feito em conjunto
- Validação com professores e estudantes
- Escrita do TCC
