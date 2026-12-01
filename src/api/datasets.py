from pathlib import Path
import io
import zipfile

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import pandas as pd
from config.settings import get_settings

settings = get_settings()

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
    filename = Path(file.filename or "").name
    extension = Path(filename).suffix.lower()
    if extension not in {".csv", ".xlsx", ".xls"}:
        raise HTTPException(415, "Formato nao suportado; use CSV ou Excel")
    content = await file.read(settings.max_upload_mb * 1024 * 1024 + 1)
    if len(content) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, "Arquivo excede o limite de upload")
    try:
        if extension == ".csv":
            df = pd.read_csv(io.BytesIO(content))
        else:
            df = pd.read_excel(io.BytesIO(content))
    except (ValueError, ImportError, OSError, zipfile.BadZipFile, pd.errors.ParserError):
        raise HTTPException(400, "Nao foi possivel interpretar o arquivo enviado") from None
    did = _counter["n"]
    _counter["n"] += 1
    _datasets[did] = {"name": filename, "df": df}
    return {"id": did, "name": filename, "shape": list(df.shape)}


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


@router.get("/")
def listar():
    return [{"id": k, "name": v["name"], "shape": list(v["df"].shape)} for k, v in _datasets.items()]
