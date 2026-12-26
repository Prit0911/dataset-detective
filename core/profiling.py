import pandas as pd

def get_overview(df: pd.DataFrame) -> dict:
    rows, columns = df.shape

    return {
        "rows": rows,
        "columns": columns,
        "column_names": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "memory_bytes": int(df.memory_usage(deep=True).sum()),
        "numerical_columns": df.select_dtypes(include=["number"]).columns.tolist(),
        "categorical_columns": df.select_dtypes(exclude=["number"]).columns.tolist(),
    }