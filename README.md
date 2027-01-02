# Backtester

## Objetivo
Proyecto sencillo en Python para hacer backtesting de una estrategia de cruce de medias móviles simples sobre datos históricos descargados desde Yahoo Finance, comparando su desempeño contra una estrategia *buy & hold*.

## Estructura
- `main.py`: punto de entrada. Define la configuración por defecto, ejecuta el backtest, muestra un reporte por consola, ejecuta una prueba de control y grafica resultados.
- `data.py`: descarga datos OHLCV ajustados desde Yahoo Finance (`yfinance`) y limpia columnas/datos faltantes.
- `strategies.py`: implementa la estrategia `cruce_medias` (genera medias móviles y la señal).
- `engine.py`: ejecuta el backtest diario (posición, operaciones, retorno de estrategia y curvas de capital).
- `metrics.py`: calcula métricas de desempeño (capital final, retorno total, CAGR, max drawdown, Sharpe, etc.).
- `requirements.txt`: dependencias de Python.

## Requisitos
- Python 3 instalado.
- Dependencias listadas en `requirements.txt`:
  - `pandas`
  - `yfinance`
  - `matplotlib`

## Instalación
1. (Opcional) Crear y activar un entorno virtual.
2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Cómo ejecutar
Ejecutar el script principal:

```bash
python main.py
```

### Configuración por defecto (`main.py`)
- Ticker: `AAPL`
- Inicio: `2022-01-01`
- Fin: `2025-01-01`
- Capital inicial: `10000`
- Media corta: `20`
- Media larga: `50`

Puedes cambiar estos valores en `main.py` para probar otros activos, periodos o parámetros.

## Cómo funciona el backtest
- **Datos**: se descargan precios históricos con `yfinance` (`auto_adjust=True`).
- **Estrategia**: cruce de medias móviles simples.
  - `Senal = 1` (dentro) cuando la media corta está por encima de la media larga.
  - `Senal = 0` (fuera) en caso contrario.
- **Ejecución (motor)**:
  - Se calcula el retorno diario del activo (`Close.pct_change()`).
  - La **posición aplicada** es la señal del día anterior (`Senal.shift(1)`), para evitar *lookahead* (la señal se aplica al día siguiente).
  - Se detectan operaciones cuando cambia la posición.
  - La estrategia aplica una **comisión de 0,1%** (`0.001`) por cada cambio de posición (entrada o salida).
  - Se construyen dos curvas de capital:
    - `Capital_Estrategia`
    - `Capital_BuyHold` (buy & hold sin comisión, según la implementación actual)
- **Métricas y salida**:
  - El programa imprime métricas en consola (capital final, retorno total, CAGR, max drawdown, Sharpe, etc.).
  - Incluye una prueba de control (`Senal = 1`) para verificar que, sin comisión, la estrategia coincide con buy & hold.
  - Muestra gráficos de precio/medias/señales y curvas de capital.

## Resultados (cruce 20/50)
| Periodo | Activo | Retorno estrategia | Retorno buy & hold | Drawdown estrategia | Drawdown buy & hold |
|---|---|---:|---:|---:|---:|
| 2022-2024 | AAPL | 10,80% | 39,84% | -29,46% | -30,91% |
| 2022-2024 | MSFT | -14,92% | 29,18% | -38,80% | -35,58% |
| 2022-2024 | KO | 5,89% | 14,91% | -16,07% | -17,27% |
| 2022-2024 | SPY | 2,82% | 28,19% | -23,09% | -24,50% |
| 2019-2021 | SPY | 53,04% | 99,68% | -14,15% | -33,72% |

## Conclusión
En 2022-2024 el cruce 20/50 rindió menos que buy & hold en los cuatro activos. En SPY 2019-2021 también rindió menos, pero su caída máxima fue menos de la mitad. Son pocas pruebas para generalizar.

## Limitaciones
- Sin deslizamiento (*slippage*) ni impuestos.
- Buy & hold sin comisión.
- Pocos activos y periodos evaluados.
- No es una recomendación de inversión.
