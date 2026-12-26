import pandas as pd


def ejecutar_backtest(datos, capital_inicial=10000):
    """
    Convierte la columna Senal (1=dentro, 0=fuera) en dinero ganado/perdido.

    Recibe un DataFrame con columnas 'Close' y 'Senal'.
    Devuelve el mismo DataFrame (copia) con columnas nuevas:
      - Retorno_Activo
      - Posicion
      - Retorno_Estrategia
      - Capital_Estrategia
      - Capital_BuyHold
    """
    datos = datos.copy()

    # Paso 1: retorno diario del activo
    datos["Retorno_Activo"] = datos["Close"].pct_change().fillna(0)

    # Paso 2: posición = señal de ayer (shift 1), rellenar NaN con 0
    datos["Posicion"] = datos["Senal"].shift(1).fillna(0)

    # Paso 3: retorno de la estrategia = posición * retorno del activo
    datos["Retorno_Estrategia"] = datos["Posicion"] * datos["Retorno_Activo"]
    
    # Paso 4: capital de la estrategia = capital_inicial * (1+ret).cumprod()
    datos["Capital_Estrategia"] = capital_inicial * (1 + datos["Retorno_Estrategia"]).cumprod()
    
    # Paso 5: capital boy & hold
    datos["Capital_BuyHold"] = capital_inicial * (1 + datos["Retorno_Activo"]).cumprod()
    return datos