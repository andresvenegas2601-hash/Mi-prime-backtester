import pandas as pd
import yfinance as yf


def descargar_datos(ticker: str, inicio: str, fin: str) -> pd.DataFrame:
    """Descarga datos OHLCV ajustados desde Yahoo Finance."""
    datos = yf.download(ticker, start=inicio, end=fin, auto_adjust=True, progress=False)
    if datos.empty:
        raise ValueError(f"No se encontraron datos para {ticker}")

    # Si las columnas vienen con dos niveles, nos quedamos con el primero
    if isinstance(datos.columns, pd.MultiIndex):
        datos.columns = datos.columns.get_level_values(0)

    return datos.dropna()