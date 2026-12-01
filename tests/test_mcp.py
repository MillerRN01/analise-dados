import pytest

from src.mcp.server import DATA_DIR, _resolve_dataset_path


def test_mcp_limita_arquivos_ao_diretorio_data():
    resolved = _resolve_dataset_path("supermarket_sales.csv")
    assert resolved.parent == DATA_DIR.resolve()


def test_mcp_rejeita_caminhos_fora_do_diretorio_data():
    with pytest.raises(ValueError, match="dentro"):
        _resolve_dataset_path("../../.env")
