# 🧪 EL LABORATORIO: Python for Traders

## La Verdad Matemática

**Nota del Autor:**

Esta semana, ante la volatilidad del mercado, surgió la duda recurrente: *¿Está mi cartera realmente diversificada o simplemente tengo diez activos que se mueven al unísono con el Nasdaq?*

Para responder, evité la intuición y recurrí al código. Utilizando la librería `seaborn` de Python, calculé la matriz de correlación de los últimos 6 meses entre los activos discutidos.

### 🔍 El Hallazgo
La correlación entre **$RKLB** y **BTC** es de apenas **0.45**, significativamente menor a lo esperado. Esto valida matemáticamente la tesis de que la infraestructura espacial está empezando a comportarse con una dinámica idiosincrática, separada del ciclo de liquidez cripto.

---
### 🚀 Cómo usar este script
Este repositorio contiene el código fuente para auditar las correlaciones de tu propio portafolio.

1. Instala las dependencias: `pip install yfinance seaborn matplotlib pandas`
2. Ejecuta el script: `python market_correlation.py`