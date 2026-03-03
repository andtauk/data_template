"""Testes de exemplo para validar a estrutura do projeto."""

from src.config import DATA_DIR, PROJECT_ROOT


def test_project_root_exists():
    """Verifica se o diretório raiz do projeto existe."""
    assert PROJECT_ROOT.exists()


def test_data_dir_exists():
    """Verifica se o diretório de dados existe."""
    assert DATA_DIR.exists()


def test_data_subdirs_exist():
    """Verifica se os subdiretórios de dados existem."""
    assert (DATA_DIR / "raw").exists()
    assert (DATA_DIR / "processed").exists()
    assert (DATA_DIR / "external").exists()
