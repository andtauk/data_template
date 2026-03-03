# CLAUDE.md - Instruções para o Agente

Este arquivo contém instruções e contexto para o Claude (ou outros agentes de IA) trabalharem efetivamente neste projeto.

## Visão Geral do Projeto

Este é um **repositório de dados** para análise, exploração e visualização. A arquitetura segue o padrão de camadas:

```
src/
├── config.py       → Configurações e constantes
├── models/         → Entidades e schemas Pydantic
├── repository/     → Acesso a dados (arquivos, APIs, BDs)
├── services/       → Lógica de negócio
└── dashboard/      → Interface Streamlit
```

## Convenções de Código

### Estilo e Formatação
- **Python 3.14+** - usar features modernas
- **Line length:** 88 caracteres (Ruff)
- **Imports:** organizados pelo Ruff/isort (stdlib → third-party → local)
- **Type hints:** obrigatórios em funções públicas
- **Docstrings:** Google style

### Nomenclatura
- **Classes:** PascalCase
- **Funções/variáveis:** snake_case
- **Constantes:** UPPER_SNAKE_CASE
- **Arquivos:** snake_case.py

### Exemplo de função bem escrita
```python
def calcular_media_sessoes(
    sessoes: list[Sessao],
    campo: str = "duracao",
) -> float:
    """Calcula a média de um campo numérico das sessões.

    Args:
        sessoes: Lista de objetos Sessao.
        campo: Nome do campo numérico a calcular.

    Returns:
        Média do campo especificado.

    Raises:
        ValueError: Se o campo não existir ou não for numérico.
    """
    valores = [getattr(s, campo) for s in sessoes]
    return sum(valores) / len(valores)
```

## Arquitetura de Camadas

### 1. Models (`src/models/`)
- Usar **Pydantic** para validação
- Um arquivo por entidade principal
- Exemplo: `models/sessao.py`

```python
from pydantic import BaseModel

class Sessao(BaseModel):
    id: str
    duracao: float
    usuario_id: str
```

### 2. Repository (`src/repository/`)
- Abstrair fonte de dados
- Retornar objetos tipados (models)
- Não conter lógica de negócio

```python
from pathlib import Path
import pandas as pd
from src.models import Sessao

class SessaoRepository:
    def __init__(self, data_path: Path):
        self.data_path = data_path

    def listar_todas(self) -> list[Sessao]:
        df = pd.read_csv(self.data_path / "sessoes.csv")
        return [Sessao(**row) for row in df.to_dict("records")]
```

### 3. Services (`src/services/`)
- Conter regras de negócio
- Usar repositories para dados
- Retornar resultados processados

```python
from src.repository import SessaoRepository

class SessaoService:
    def __init__(self, repository: SessaoRepository):
        self.repository = repository

    def calcular_estatisticas(self) -> dict:
        sessoes = self.repository.listar_todas()
        return {
            "total": len(sessoes),
            "media_duracao": sum(s.duracao for s in sessoes) / len(sessoes),
        }
```

### 4. Dashboard (`src/dashboard/`)
- Usar Streamlit
- Importar services, não acessar dados diretamente
- Componentes reutilizáveis em arquivos separados

## Comandos Úteis

```bash
# Ambiente
uv sync                      # Instalar dependências
source .venv/bin/activate    # Ativar venv

# Qualidade
uv run ruff check .          # Lint
uv run ruff format .         # Format
uv run ty check              # Type check
uv run pre-commit run -a     # Todos os hooks

# Testes
uv run pytest                # Rodar testes
uv run pytest --cov          # Com coverage

# Dashboard
uv run streamlit run src/dashboard/app.py --server.port 8502
```

## Paths Importantes

- **Dados brutos:** `data/raw/`
- **Dados processados:** `data/processed/`
- **Notebooks:** `notebooks/`
- **Config central:** `src/config.py`

## Ao Criar Novos Arquivos

1. **Model:** `src/models/<entidade>.py`
2. **Repository:** `src/repository/<entidade>_repository.py`
3. **Service:** `src/services/<entidade>_service.py`
4. **Teste:** `tests/test_<modulo>.py`

## Ao Modificar Código

1. Manter type hints
2. Rodar `uv run ty check` após alterações
3. Adicionar/atualizar testes
4. Seguir padrões existentes
5. **Atualizar README.md** se adicionar features, dependências ou configurações
6. **Usar `config.py`** para constantes e paths (não hardcodar valores)

## Debug

- Usar **F5** no VS Code para debugar o Streamlit
- Breakpoints funcionam normalmente
- Console de debug disponível

## Dependências

Para adicionar dependências:
```bash
uv add <pacote>           # Produção
uv add --dev <pacote>     # Desenvolvimento
```

## Não Fazer

- ❌ Acessar dados diretamente no dashboard
- ❌ Colocar lógica de negócio em repositories
- ❌ Ignorar type hints em funções públicas
- ❌ Commitar arquivos de dados grandes
- ❌ Usar `print()` para debug (usar logging ou breakpoints)
