import json
from pathlib import Path
from typing import Literal

import pandas as pd
from fastmcp import FastMCP

mcp = FastMCP("analise-dados-mcp")
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
ALLOWED_EXTENSIONS = {".csv", ".xlsx", ".xls"}


def _resolve_dataset_path(file_path: str) -> Path:
    path = (DATA_DIR / file_path).resolve()
    try:
        path.relative_to(DATA_DIR.resolve())
    except ValueError as exc:
        raise ValueError("O arquivo deve estar dentro do diretorio data do projeto") from exc
    if path.suffix.lower() not in ALLOWED_EXTENSIONS or not path.is_file():
        raise ValueError("Informe um arquivo CSV ou Excel existente dentro de data")
    return path


def _read_dataset(file_path: str) -> pd.DataFrame:
    path = _resolve_dataset_path(file_path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    return pd.read_excel(path)


@mcp.tool()
def read_metadata(file_path: str) -> dict:
    """Profile a CSV/Excel file inside the project's data directory."""
    df = _read_dataset(file_path)
    return {
        "shape": list(df.shape),
        "columns": list(df.columns),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "nulls": {c: int(df[c].isna().sum()) for c in df.columns},
        "sample": json.loads(df.head(5).to_json(orient="records", date_format="iso")),
    }


@mcp.tool()
def analyze_dataset(
    file_path: str,
    operation: Literal["describe", "correlation", "nulls", "sample"] = "describe",
    columns: list[str] | None = None,
) -> dict:
    """Run a predefined analysis on a CSV/Excel file inside data; arbitrary code is not accepted."""
    df = _read_dataset(file_path)
    if columns:
        missing = [column for column in columns if column not in df.columns]
        if missing:
            raise ValueError(f"Colunas desconhecidas: {', '.join(missing)}")
        df = df[columns]

    if operation == "describe":
        result = json.loads(df.describe(include="all").fillna("").to_json())
    elif operation == "correlation":
        result = json.loads(df.select_dtypes(include="number").corr().fillna(0).to_json())
    elif operation == "nulls":
        result = {column: int(count) for column, count in df.isna().sum().items()}
    else:
        result = json.loads(df.head(10).to_json(orient="records", date_format="iso"))
    return {"operation": operation, "result": result}


if __name__ == "__main__":
    mcp.run()
