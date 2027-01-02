import pandas as pd


def ejecutar_backtest(datos: pd.DataFrame, capital_inicial: float = 10000, comision: float = 0.001) -> pd.DataFrame:
    """
    Convierte la columna Senal (1=dentro, 0=fuera) en dinero ganado/perdido.

    Recibe un DataFrame con columnas 'Close' y 'Senal'.
    Devuelve una copia con columnas nuevas:
      - Retorno_Activo
      - Posicion
      - Operacion
      - Retorno_Estrategia
      - Capital_Estrategia
      - Capital_BuyHold
    """
    datos = datos.copy()

    # Retorno diario del activo
    datos["Retorno_Activo"] = datos["Close"].pct_change().fillna(0)

    # Posición = señal de ayer (evita lookahead). NaN inicial se asume fuera.
    datos["Posicion"] = datos["Senal"].shift(1).fillna(0)

    # Operación = cambio en la posición (1 = entra o sale, 0 = se mantiene)
    datos["Operacion"] = datos["Posicion"].diff().abs().fillna(0)

    # Retorno de la estrategia = posición * retorno del activo - costo por operación
    datos["Retorno_Estrategia"] = datos["Posicion"] * datos["Retorno_Activo"] - datos["Operacion"] * comision

    # Curvas de capital
    datos["Capital_Estrategia"] = capital_inicial * (1 + datos["Retorno_Estrategia"]).cumprod()
    datos["Capital_BuyHold"] = capital_inicial * (1 + datos["Retorno_Activo"]).cumprod()

    return datos
