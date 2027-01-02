import matplotlib.pyplot as plt

from data import descargar_datos
from engine import ejecutar_backtest
from metrics import calcular_metricas
from strategies import cruce_medias


# Configuración por defecto (fácil de cambiar o parametrizar)
TICKER = "AAPL"
INICIO = "2022-01-01"
FIN = "2025-01-01"
CAPITAL_INICIAL = 10000
MEDIA_CORTA = 20
MEDIA_LARGA = 50


def correr_backtest(
    ticker: str,
    inicio: str,
    fin: str,
    corta: int = 20,
    larga: int = 50,
    capital_inicial: float = 10000,
) -> tuple:
    """Descarga datos, aplica la estrategia y ejecuta el backtest."""
    datos = descargar_datos(ticker, inicio, fin)
    datos = cruce_medias(datos, corta=corta, larga=larga)
    resultados = ejecutar_backtest(datos, capital_inicial=capital_inicial)
    metricas = calcular_metricas(resultados, capital_inicial=capital_inicial)
    
    return datos, resultados, metricas


def prueba_control(datos, capital_inicial: float = 10000) -> tuple[float, float, bool]:
    """Verifica que con Senal=1 la estrategia iguala al buy & hold."""
    datos_control = datos.copy()
    datos_control["Senal"] = 1
    res=ejecutar_backtest(datos_control, capital_inicial=capital_inicial, comision=0)
    cap_estrategia = float(res["Capital_Estrategia"].iloc[-1])
    cap_buy_hold = float(res["Capital_BuyHold"].iloc[-1])
    coincide = abs(cap_estrategia - cap_buy_hold) < 1e-6
    return cap_estrategia, cap_buy_hold, coincide


def imprimir_reporte(metricas: dict, control: tuple | None = None, titulo: str = "BACKTEST REAL") -> None:
    """Muestra métricas por consola."""
    if control is not None:
        cap_est, cap_bh, coincide = control
        print("=== PRUEBA DE CONTROL (Senal = 1) ===")
        print(f"Capital final Estrategia: {cap_est:,.2f}")
        print(f"Capital final Buy & Hold : {cap_bh:,.2f}")
        print(f"¿Coinciden?: {coincide}")

    print(f"\n=== {titulo} ===")
    print(f"Capital final Estrategia : {metricas['capital_final_estrategia']:,.2f}")
    print(f"Capital final Buy & Hold  : {metricas['capital_final_buy_hold']:,.2f}")
    print(f"Retorno total Estrategia  : {metricas['retorno_total_estrategia']:.2%}")
    print(f"Retorno total Buy & Hold   : {metricas['retorno_total_buy_hold']:.2%}")
    print(f"CAGR Estrategia           : {metricas['cagr']:.2%}")
    print(f"Max Drawdown              : {metricas['max_drawdown']:.2%}")
    print(f"Max Drawdown Buy & Hold   : {metricas['max_drawdown_buy_hold']:.2%}")
    print(f"Sharpe                    : {metricas['sharpe']:.2f}")


def graficar(resultados, ticker: str, corta: int, larga: int) -> None:
    """Grafica precio, medias, señales y curva de capital."""
    cambios = resultados["Senal"].diff()
    compras = resultados[cambios == 1]
    ventas = resultados[cambios == -1]

    fig, (ax_price, ax_cap) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

    ax_price.plot(resultados.index, resultados["Close"], label="Cierre", alpha=0.5)
    ax_price.plot(resultados.index, resultados["MA_corta"], label=f"Media {corta}")
    ax_price.plot(resultados.index, resultados["MA_larga"], label=f"Media {larga}")
    ax_price.scatter(compras.index, compras["Close"], marker="^", color="green", s=100, label="Compra", zorder=5)
    ax_price.scatter(ventas.index, ventas["Close"], marker="v", color="red", s=100, label="Venta", zorder=5)
    ax_price.set_title(f"{ticker}: cruce de medias móviles ({corta}/{larga})")
    ax_price.set_ylabel("Precio (USD)")
    ax_price.legend()
    ax_price.grid(alpha=0.3)

    ax_cap.plot(resultados.index, resultados["Capital_Estrategia"], label="Capital Estrategia")
    ax_cap.plot(resultados.index, resultados["Capital_BuyHold"], label="Capital Buy & Hold")
    ax_cap.set_ylabel("Capital (USD)")
    ax_cap.legend()
    ax_cap.grid(alpha=0.3)

    plt.show()


def main() -> None:
    datos, resultados, metricas = correr_backtest(
        ticker=TICKER,
        inicio=INICIO,
        fin=FIN,
        corta=MEDIA_CORTA,
        larga=MEDIA_LARGA,
        capital_inicial=CAPITAL_INICIAL,
    )
    control = prueba_control(datos, capital_inicial=CAPITAL_INICIAL)
    imprimir_reporte(
        metricas,
        control=control,
        titulo=f"BACKTEST REAL (cruce {MEDIA_CORTA}/{MEDIA_LARGA})",
    )
    print(f"Operaciones               : {int(resultados['Operacion'].sum())}")
    graficar(resultados, ticker=TICKER, corta=MEDIA_CORTA, larga=MEDIA_LARGA)


if __name__ == "__main__":
    main()


