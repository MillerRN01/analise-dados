from pathlib import Path

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import io
import pandas as pd

def load_example_dataset():
    csv_path = Path(__file__).resolve().parents[2] / "data" / "supermarket_sales.csv"
    if not csv_path.exists():
        return None
    df = pd.read_csv(csv_path)
    did = _counter["n"]
    _counter["n"] += 1
    _datasets[did] = {"name": "supermarket_sales.csv", "df": df}
    return did

router = APIRouter(prefix="/datasets", tags=["datasets"])

_datasets: Dict[int, Dict[str, Any]] = {}
_counter = {"n": 1}


class ProfileOut(BaseModel):
    id: int
    name: str
    shape: List[int]
    columns: List[str]
    dtypes: Dict[str, str]
    nulls: Dict[str, int]
    sample: List[Dict[str, Any]]


@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    try:
        if file.filename.endswith(".csv"):
            df = pd.read_csv(io.BytesIO(content))
        elif file.filename.endswith((".xlsx", ".xls")):
            df = pd.read_excel(io.BytesIO(content))
        else:
            raise HTTPException(400, "Formato nao suportado")
    except Exception as e:
        raise HTTPException(400, f"Erro ao ler arquivo: {e}")
    did = _counter["n"]
    _counter["n"] += 1
    _datasets[did] = {"name": file.filename, "df": df}
    return {"id": did, "name": file.filename, "shape": list(df.shape)}


@router.get("/{did}/profile", response_model=ProfileOut)
def profile(did: int):
    if did not in _datasets:
        raise HTTPException(404, "Dataset nao encontrado")
    df = _datasets[did]["df"]
    return ProfileOut(
        id=did,
        name=_datasets[did]["name"],
        shape=list(df.shape),
        columns=list(df.columns),
        dtypes={c: str(t) for c, t in df.dtypes.items()},
        nulls={c: int(df[c].isna().sum()) for c in df.columns},
        sample=df.head(5).to_dict(orient="records"),
    )


@router.get("/{did}/describe")
def describe(did: int):
    if did not in _datasets:
        raise HTTPException(404, "Dataset nao encontrado")
    df = _datasets[did]["df"]
    return {"describe": df.describe(include="all").fillna("").to_dict()}


@router.get("/{did}/correlation")
def correlation(did: int):
    if did not in _datasets:
        raise HTTPException(404, "Dataset nao encontrado")
    df = _datasets[did]["df"]
    num = df.select_dtypes(include="number")
    if num.empty:
        return {"correlation": {}}
    return {"correlation": num.corr().fillna(0).to_dict()}


@router.get("/{did}/nulls")
def nulls(did: int):
    if did not in _datasets:
        raise HTTPException(404, "Dataset nao encontrado")
    df = _datasets[did]["df"]
    return {"nulls": {c: int(df[c].isna().sum()) for c in df.columns}}


@router.post("/load-example")
def load_example():
    did = load_example_dataset()
    if did is None:
        raise HTTPException(404, "Dataset de exemplo nao encontrado")
    return {"id": did, "name": "supermarket_sales.csv"}
def listar():
    return [{"id": k, "name": v["name"], "shape": list(v["df"].shape)} for k, v in _datasets.items()]
