from fastmcp import FastMCP
import pandas as pd

mcp = FastMCP("analise-dados-mcp")


@mcp.tool()
def read_metadata(file_path: str) -> dict:
    """Profile a CSV/Excel file: shape, dtypes, null counts."""
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    return {
        "shape": list(df.shape),
        "columns": list(df.columns),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "nulls": {c: int(df[c].isna().sum()) for c in df.columns},
        "sample": df.head(5).to_dict(orient="records"),
    }


@mcp.tool()
def run_pandas_code(code: str, file_path: str = "") -> dict:
    """Execute pandas code in a restricted sandbox. Must assign result."""
    namespace = {"pd": pd, "np": __import__("numpy")}
    if file_path:
        if file_path.endswith(".csv"):
            namespace["df"] = pd.read_csv(file_path)
        else:
            namespace["df"] = pd.read_excel(file_path)
    exec(code, {"__builtins__": {}}, namespace)
    result = namespace.get("result", None)
    return {"result": str(result) if result is not None else None}


if __name__ == "__main__":
    mcp.run()
