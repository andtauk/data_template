# Session Insights

## Descrição Geral

Este é um **repositório de dados** estruturado para análise, exploração e visualização de dados. O projeto segue uma arquitetura modular que separa claramente responsabilidades: repositórios para acesso a dados, serviços para lógica de negócio, modelos para definição de entidades e um dashboard interativo com Streamlit.

O objetivo é servir como template reutilizável para projetos de ciência de dados e análise exploratória.

---

## 🤖 Vibe Coding com Claude

O projeto inclui um arquivo `CLAUDE.md` com instruções específicas para o Claude (ou outros agentes de IA). Este arquivo contém:

- Convenções de código e nomenclatura
- Arquitetura de camadas com exemplos
- Comandos úteis
- Regras do que fazer e não fazer

**Como usar:** Abra o projeto no VS Code com o Copilot/Claude e ele automaticamente lerá o `CLAUDE.md` para entender o contexto.

---

## 🔄 O que Renomear

Este projeto usa nomes genéricos (`src/`, `session-insights`). Para adaptar ao seu projeto:

| Local | O que mudar |
|-------|-------------|
| `pyproject.toml` | Alterar `name = "session-insights"` para o nome do seu projeto |
| `pyproject.toml` | Alterar `description` |
| Pasta raiz | Renomear a pasta do repositório |

---

## 📁 Arquitetura do Projeto

```
.
├── pyproject.toml          # Configuração do projeto e dependências
├── README.md               # Documentação
├── CLAUDE.md               # Instruções para agentes de IA
├── .gitignore              # Arquivos ignorados pelo git
├── .python-version         # Versão do Python (usado pelo uv/pyenv)
├── .env                    # Variáveis de ambiente (não commitado)
├── .pre-commit-config.yaml # Configuração de pre-commit hooks
├── uv.lock                 # Lock file de dependências
├── data/                   # Diretório de dados
│   ├── external/           # Dados de fontes externas
│   ├── processed/          # Dados processados/transformados
│   └── raw/                # Dados brutos originais
├── notebooks/              # Jupyter notebooks para exploração
├── src/                    # Código fonte principal
│   ├── __init__.py         # Inicialização do pacote
│   ├── config.py           # Configurações centralizadas (paths, constantes)
│   ├── dashboard/          # Dashboard Streamlit
│   │   ├── __init__.py
│   │   ├── app.py          # Aplicação principal do dashboard
│   │   └── pages/          # Páginas adicionais do dashboard
│   ├── models/             # Modelos/Entidades (Pydantic, dataclasses)
│   ├── repository/         # Acesso a dados (leitura/escrita de arquivos, APIs)
│   └── services/           # Lógica de negócio e processamento
└── tests/                  # Testes automatizados
```

### Camadas da Arquitetura

| Camada | Responsabilidade |
|--------|------------------|
| **config** | Configurações globais, paths de dados, variáveis de ambiente |
| **models** | Definição de entidades e schemas (Pydantic para validação) |
| **repository** | Acesso a dados: leitura de CSVs, conexões com BDs, chamadas de API |
| **services** | Regras de negócio, transformações, agregações |
| **dashboard** | Interface visual interativa com Streamlit |

### Arquivos de Configuração VS Code

```
.vscode/
├── settings.json      # Configurações do editor (formatação, linting)
├── launch.json        # Configurações de debug (F5)
└── extensions.json    # Extensões recomendadas
```

---

## 🛠️ Instalação com UV

Este projeto utiliza o [uv](https://docs.astral.sh/uv/) como gerenciador de pacotes Python. O `uv` é extremamente rápido e substitui `pip`, `pip-tools` e `virtualenv`.

### Instalação do UV

```bash
# Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Ou via pip
pip install uv
```

### Setup do Projeto

```bash
# Clonar o repositório
git clone <url-do-repositorio>
cd meu-projeto

# Copiar arquivo de variáveis de ambiente
cp .env.example .env

# Criar ambiente virtual e instalar dependências
uv sync

# Ativar o ambiente virtual
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
```

### Comandos Úteis do UV

```bash
# Instalar dependência de produção
uv add <pacote>

# Instalar dependência de desenvolvimento
uv add --dev <pacote>

# Remover dependência
uv remove <pacote>

# Atualizar todas as dependências
uv sync --upgrade

# Executar script sem ativar venv
uv run python script.py
```

---

## 🧩 Extensões Recomendadas (VS Code)

O projeto inclui um arquivo `.vscode/extensions.json` que automaticamente sugere as extensões quando você abre o projeto. Clique em "Install All" na notificação ou instale manualmente:

| Extensão | ID | Descrição |
|----------|-----|-----------|
| **Python** | `ms-python.python` | Suporte Python completo |
| **Pylance** | `ms-python.vscode-pylance` | Language server com type checking |
| **Ruff** | `charliermarsh.ruff` | Linter e formatter ultra-rápido |
| **Python Debugger** | `ms-python.debugpy` | Debugger Python |
| **Jupyter** | `ms-toolsai.jupyter` | Suporte a notebooks |
| **Even Better TOML** | `tamasfe.even-better-toml` | Suporte a arquivos TOML |

---

## 🔧 Ferramentas de Qualidade de Código

### Ruff

[Ruff](https://docs.astral.sh/ruff/) é um linter e formatter Python extremamente rápido (escrito em Rust). Substitui `flake8`, `black`, `isort` e outros.

**Configuração em `pyproject.toml`:**

```toml
[tool.ruff]
line-length = 88
target-version = "py312"
select = ["E", "F", "I", "N", "UP", "B", "C90", "PL"]
```

**Regras ativadas:**
- `E` - pycodestyle errors
- `F` - pyflakes
- `I` - isort (organização de imports)
- `N` - pep8-naming
- `UP` - pyupgrade (modernização de sintaxe)
- `B` - flake8-bugbear (bugs comuns)
- `C90` - mccabe (complexidade ciclomática)
- `PL` - pylint

**Integração VS Code:** O Ruff formata e corrige automaticamente ao salvar o arquivo.

---

### Pyright

[Pyright](https://microsoft.github.io/pyright/) é o type checker usado pelo Pylance no VS Code. Verifica tipos estáticos em Python.

**Configuração em `pyproject.toml`:**

```toml
[tool.pyright]
executionEnvironments = [{ root = "." }]
typeCheckingMode = "basic"
include = ["src", "data", "tests", "notebooks"]
pythonVersion = "3.14"
reportMissingTypeStubs = false
```

**Modos de verificação:**
- `off` - Desabilitado
- `basic` - Verificações básicas (recomendado para começar)
- `standard` - Verificações mais rigorosas
- `strict` - Verificação completa de tipos

---

### Ty (Type Checker)

[Ty](https://github.com/astral-sh/ty) é um type checker experimental da Astral (mesmos criadores do Ruff e UV). Extremamente rápido e escrito em Rust.

**Configuração em `pyproject.toml`:**

```toml
[tool.ty.environment]
python = ".venv"
```

**Uso:**
```bash
# Verificar tipos
uv run ty check

# Ou diretamente
ty check
```

---

## 🐛 Debug no VS Code

O projeto já vem configurado para debug com **F5**. A configuração está em `.vscode/launch.json`.

### Como usar

1. Abra o VS Code no diretório do projeto
2. Coloque breakpoints no código (clique na margem esquerda)
3. Pressione **F5** para iniciar o debug
4. O dashboard Streamlit será iniciado automaticamente na porta 8502
5. Acesse http://localhost:8502 no navegador

### Configuração do Debug

```jsonc
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Streamlit",
            "type": "debugpy",
            "request": "launch",
            "module": "streamlit",
            "args": [
                "run",
                "src/dashboard/app.py",
                "--server.port",
                "8502"
            ],
            "justMyCode": true
        }
    ]
}
```

**Opções importantes:**
- `module`: Executa Streamlit como módulo Python
- `args`: Argumentos passados ao Streamlit
- `justMyCode`: `true` para debugar apenas seu código (ignora internals do Streamlit)

### Dicas de Debug

- **F5** - Iniciar/continuar debug
- **F9** - Alternar breakpoint
- **F10** - Step over (próxima linha)
- **F11** - Step into (entrar na função)
- **Shift+F11** - Step out (sair da função)
- **Shift+F5** - Parar debug

---

## 📦 Dependências Principais

| Pacote | Descrição |
|--------|-----------|
| `pandas` | Manipulação e análise de dados |
| `streamlit` | Dashboard interativo |
| `plotly` | Gráficos interativos |
| `matplotlib` / `seaborn` | Visualização de dados |
| `scikit-learn` | Machine learning |
| `scipy` / `statsmodels` | Análise estatística |
| `pydantic` | Validação de dados e schemas |
| `ruff` | Linter e formatter |

---

## 🧪 Testes

O projeto usa [pytest](https://docs.pytest.org/) para testes automatizados.

### Executar testes

```bash
# Rodar todos os testes
uv run pytest

# Com verbose
uv run pytest -v

# Com coverage
uv run pytest --cov=src

# Arquivo específico
uv run pytest tests/test_config.py
```

### Estrutura de testes

```
tests/
├── __init__.py
├── test_config.py      # Testes de configuração (exemplo)
├── test_models/        # Testes de models
├── test_repository/    # Testes de repositories
└── test_services/      # Testes de services
```

---

## 🪝 Pre-commit Hooks

O projeto usa [pre-commit](https://pre-commit.com/) para garantir qualidade do código antes de cada commit.

### Configurar pre-commit

```bash
# Instalar hooks (rodar apenas uma vez)
uv run pre-commit install

# Rodar manualmente em todos os arquivos
uv run pre-commit run --all-files
```

### Hooks configurados

| Hook | Descrição |
|------|-----------|
| **ruff** | Linting e auto-fix |
| **ruff-format** | Formatação de código |
| **ty** | Type checking |

---

## 🚀 Executando o Projeto

```bash
# Ativar ambiente virtual
source .venv/bin/activate

# Executar dashboard
streamlit run src/dashboard/app.py --server.port 8502

# Ou usar uv run
uv run streamlit run src/dashboard/app.py --server.port 8502
```

---

## 📝 Licença

[Adicionar licença do projeto]
