# main.py
import matplotlib.pyplot as plt
from data import descargar_datos
from strategies import cruce_medias
from engine import ejecutar_backtest


def main():
    # 1. Carga de datos y estrategia
    datos = descargar_datos("AAPL", "2022-01-01", "2025-01-01")
    datos = cruce_medias(datos, corta=20, larga=50)

    cambios = datos["Senal"].diff()
    compras = datos[cambios == 1]
    ventas = datos[cambios == -1]

    # 2. Prueba de control (Senal = 1)
    datos_control = datos.copy()
    datos_control["Senal"] = 1
    res_control = ejecutar_backtest(datos_control)

    print("=== PRUEBA DE CONTROL (Senal = 1) ===")
    print(f"Capital final Estrategia: {res_control['Capital_Estrategia'].iloc[-1]:,.2f}")
    print(f"Capital final Buy & Hold : {res_control['Capital_BuyHold'].iloc[-1]:,.2f}")
    coincide = abs(
        res_control["Capital_Estrategia"].iloc[-1]
        - res_control["Capital_BuyHold"].iloc[-1]
    ) < 1e-6
    print("¿Coinciden?", coincide)

    # 3. Backtest real
    res = ejecutar_backtest(datos)
    print("\n=== BACKTEST REAL (cruce 20/50) ===")
    print(f"Capital final Estrategia: {res['Capital_Estrategia'].iloc[-1]:,.2f}")
    print(f"Capital final Buy & Hold : {res['Capital_BuyHold'].iloc[-1]:,.2f}")

    # 4. Gráfica
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(datos.index, datos["Close"], label="Cierre", alpha=0.5)
    ax.plot(datos.index, datos["MA_corta"], label="Media 20")
    ax.plot(datos.index, datos["MA_larga"], label="Media 50")
    ax.scatter(compras.index, compras["Close"], marker="^", color="green", s=100, label="Compra", zorder=5)
    ax.scatter(ventas.index, ventas["Close"], marker="v", color="red", s=100, label="Venta", zorder=5)
    ax.set_title("AAPL: cruce de medias móviles (20/50)")
    ax.set_ylabel("Precio (USD)")
    ax.legend()
    ax.grid(alpha=0.3)
    plt.show()


if __name__ == "__main__":
    main()