#!/bin/bash
# Script para criar um novo projeto a partir do template

set -e

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Diretório do template (onde este script está)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="$(dirname "$SCRIPT_DIR")"

# Função de ajuda
show_help() {
    echo "Uso: $0 <nome-projeto> [diretório-destino]"
    echo ""
    echo "Argumentos:"
    echo "  nome-projeto       Nome do novo projeto (usado no pyproject.toml)"
    echo "  diretório-destino  Onde criar o projeto (padrão: ../nome-projeto)"
    echo ""
    echo "Exemplo:"
    echo "  $0 meu-novo-projeto"
    echo "  $0 meu-novo-projeto /home/user/projetos/meu-novo-projeto"
}

# Verificar argumentos
if [ -z "$1" ]; then
    echo -e "${RED}Erro: Nome do projeto é obrigatório${NC}"
    show_help
    exit 1
fi

PROJETO_NOME="$1"
PROJETO_DIR="${2:-$(dirname "$TEMPLATE_DIR")/$PROJETO_NOME}"

# Verificar se diretório já existe
if [ -d "$PROJETO_DIR" ]; then
    echo -e "${RED}Erro: Diretório já existe: $PROJETO_DIR${NC}"
    exit 1
fi

echo -e "${GREEN}Criando projeto: $PROJETO_NOME${NC}"
echo -e "Destino: $PROJETO_DIR"
echo ""

# Criar diretório e copiar arquivos
echo -e "${YELLOW}[1/5] Copiando arquivos do template...${NC}"
mkdir -p "$PROJETO_DIR"
rsync -av --exclude='.git' \
          --exclude='.venv' \
          --exclude='__pycache__' \
          --exclude='*.pyc' \
          --exclude='.ruff_cache' \
          --exclude='.pytest_cache' \
          --exclude='scripts/criar_projeto.sh' \
          "$TEMPLATE_DIR/" "$PROJETO_DIR/"

# Atualizar pyproject.toml
echo -e "${YELLOW}[2/5] Atualizando pyproject.toml...${NC}"
sed -i "s/name = \"meu-projeto\"/name = \"$PROJETO_NOME\"/" "$PROJETO_DIR/pyproject.toml"
sed -i "s/description = \"Add your description here\"/description = \"Projeto $PROJETO_NOME\"/" "$PROJETO_DIR/pyproject.toml"

# Atualizar README.md
echo -e "${YELLOW}[3/5] Atualizando README.md...${NC}"
cat > "$PROJETO_DIR/README.md" << EOF
# $PROJETO_NOME

Projeto criado a partir do data_template.

## Setup

\`\`\`bash
uv sync
source .venv/bin/activate
\`\`\`

## Dashboard

\`\`\`bash
uv run streamlit run src/dashboard/app.py --server.port 8502
\`\`\`

## Estrutura

\`\`\`
src/
├── config.py       → Configurações e constantes
├── models/         → Entidades e schemas Pydantic
├── repository/     → Acesso a dados
├── services/       → Lógica de negócio
└── dashboard/      → Interface Streamlit
\`\`\`
EOF

# Inicializar Git
echo -e "${YELLOW}[4/5] Inicializando repositório Git...${NC}"
cd "$PROJETO_DIR"
git init
git add .
git commit -m "Initial commit from data_template"

# Instalar dependências
echo -e "${YELLOW}[5/5] Instalando dependências com uv...${NC}"
if command -v uv &> /dev/null; then
    uv sync
else
    echo -e "${RED}uv não encontrado. Execute 'uv sync' manualmente.${NC}"
fi

echo ""
echo -e "${GREEN}✓ Projeto criado com sucesso!${NC}"
echo ""
echo "Próximos passos:"
echo "  cd $PROJETO_DIR"
echo "  source .venv/bin/activate"
echo "  uv run streamlit run src/dashboard/app.py --server.port 8502"
