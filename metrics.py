def calcular_metricas(resultado, capital_inicial=10000):
    capital_final_est = resultado["Capital_Estrategia"].iloc[-1]
    capital_final_bh  = resultado["Capital_BuyHold"].iloc[-1]

    retorno_estrategia = capital_final_est / capital_inicial - 1
    retorno_buyhold    = capital_final_bh  / capital_inicial - 1

    serie_est = resultado["Capital_Estrategia"]
    drawdown_est = (serie_est / serie_est.cummax() - 1).min()

    serie_bh = resultado["Capital_BuyHold"]
    drawdown_bh = (serie_bh / serie_bh.cummax() - 1).min()

    cambios = resultado["Posicion"].diff()
    operaciones = (cambios == 1).sum()

    # --- CAGR y Sharpe de la estrategia (necesarios para main.py) ---
    retornos_diarios = serie_est.pct_change().dropna()
    dias = len(serie_est)
    anios = dias / 252
    cagr = (capital_final_est / capital_inicial) ** (1 / anios) - 1 if anios > 0 else 0

    if retornos_diarios.std() != 0:
        sharpe = (retornos_diarios.mean() / retornos_diarios.std()) * (252 ** 0.5)
    else:
        sharpe = 0

    return {
        "capital_final_estrategia": capital_final_est,
        "capital_final_buy_hold": capital_final_bh,
        "retorno_total_estrategia": retorno_estrategia,
        "retorno_total_buy_hold": retorno_buyhold,
        "cagr": cagr,
        "max_drawdown": drawdown_est,
        "max_drawdown_buy_hold": drawdown_bh,
        "sharpe": sharpe,
        # extras por si los usas en pruebas de control
        "drawdown_buy_hold": drawdown_bh,
        "operaciones": int(operaciones),
    }
    
    
    Capital_BuyHold