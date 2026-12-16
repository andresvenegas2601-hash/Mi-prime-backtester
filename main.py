import yfinance as yf
import matplotlib.pyplot as plt

datos = yf.download("AAPL", start="2022-01-01", end="2025-01-01")
datos["Close"].plot(title="Precio de cierre de AAPL (USD)")
plt.show()