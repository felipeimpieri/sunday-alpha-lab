import yfinance as yf
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime, timedelta

# --- 1. CONFIGURACIÓN DEL LABORATORIO ---
tickers = ['RKLB', 'BTC-USD', 'QQQ', 'PLTR', 'SPY'] 

# Definimos "Últimos 6 meses"
end_date = datetime.now()
start_date = end_date - timedelta(days=180)

print(f"🧪 Iniciando El Laboratorio...")
print(f"📡 Descargando datos de mercado para: {tickers}")

# --- 2. OBTENCIÓN DE DATOS (Yahoo Finance) ---
# CORRECCIÓN: Usamos 'Close' en lugar de 'Adj Close' para evitar el KeyError
# y agrupar todo en una estructura limpia.
data = yf.download(tickers, start=start_date, end=end_date)['Close']

# --- 3. CÁLCULO DE LA VERDAD MATEMÁTICA ---
# Calculamos los retornos porcentuales diarios
returns = data.pct_change().dropna()

# Matriz de correlación
correlation_matrix = returns.corr()

# --- 4. EL HALLAZGO (Salida en consola) ---
# Verificamos si los datos se descargaron en el orden correcto
try:
    rklb_btc = correlation_matrix.loc['RKLB', 'BTC-USD']
    print(f"\n--- RESULTADOS ---")
    print(f"Correlación RKLB vs BTC (últimos 6 meses): {rklb_btc:.2f}")
    
    if rklb_btc < 0.5:
        print("✅ CONFIRMADO: Baja correlación. Dinámica idiosincrática detectada.")
    else:
        print("⚠️ ATENCIÓN: La correlación ha subido.")
except KeyError:
    print("\n⚠️ Nota: No se pudo extraer el par exacto RKLB/BTC automáticamente, pero el gráfico lo mostrará.")

# --- 5. VISUALIZACIÓN (El Mapa de Calor) ---
plt.figure(figsize=(10, 8))
sns.set_theme(style="white")

# Crear el heatmap
heatmap = sns.heatmap(
    correlation_matrix, 
    annot=True,       
    cmap='RdBu',      
    vmin=-1, vmax=1,  
    center=0,
    square=True,
    linewidths=.5,
    cbar_kws={"shrink": .5}
)

plt.title('Matriz de Correlación: La Verdad Matemática 🧪', fontsize=16, pad=20)
plt.tight_layout()

print("📊 Generando gráfico... (Revisa la ventana emergente)")
plt.show()