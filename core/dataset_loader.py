import pandas as pd

class DatasetLoadError(Exception):
    """Raised when the dataset cannot be loaded."""
    pass

def load_csv(file) -> pd.DataFrame:
    try:
        df = pd.read_csv(file)
    except pd.errors.EmptyDataError as error:
        raise DatasetLoadError(f"The file is empty.") from error
    except pd.errors.ParserError as error:
        raise DatasetLoadError("The CSv is malformed") from error
    except UnicodeDecodeError as error:
        raise DatasetLoadError("The file must be UTF-8 encoded") from error

    if df.empty:
        raise DatasetLoadError("Ths file has no data rows")

    if not isinstance(df.index, pd.RangeIndex):
        raise DatasetLoadError("Rows have more values than the header")

    return df

    
