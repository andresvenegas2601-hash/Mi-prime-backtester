import pandas as pd


def cruce_medias(datos: pd.DataFrame, corta: int = 20, larga: int = 50) -> pd.DataFrame:
    """Señal = 1 (dentro) cuando la media corta está por encima de la larga, 0 (fuera) si no."""
    if corta >= larga:
        raise ValueError("La media corta debe ser menor que la larga")

    resultado = datos.copy()
    resultado["MA_corta"] = resultado["Close"].rolling(corta).mean()
    resultado["MA_larga"] = resultado["Close"].rolling(larga).mean()
    resultado["Senal"] = (resultado["MA_corta"] > resultado["MA_larga"]).astype(int)
    return resultado
