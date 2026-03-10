import requests
import csv
import os
from datetime import datetime, timedelta

# === CONFIGURAÇÕES ===
ACTIVO = "R_100"               # Ex: R_100, Volatility 75, etc.
INTERVALO = 60                 # Em segundos (60 = 1 minuto)
QUANTIDADE = 100               # Quantos candles deseja puxar

# Calcular timestamps (agora e X minutos atrás)
agora = int(datetime.utcnow().timestamp())
inicio = agora - (QUANTIDADE * INTERVALO)

# Criar diretório de destino
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
CSV_PATH = os.path.join(DATA_DIR, 'candles.csv')

# URL da API REST da Deriv
url = (
    f"https://api.deriv.com/api/v1/ticks_history?"
    f"ticks_history={ACTIVO}"
    f"&start={inicio}"
    f"&end={agora}"
    f"&style=candles"
    f"&granularity={INTERVALO}"
    f"&count={QUANTIDADE}"
)

print("🔄 Baixando candles via HTTP...")

# Requisição
response = requests.get(url)
data = response.json()

if "candles" in data.get("history", {}):
    candles = data["history"]["candles"]

    with open(CSV_PATH, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['epoch', 'open', 'high', 'low', 'close'])
        for c in candles:
            writer.writerow([c['epoch'], c['open'], c['high'], c['low'], c['close']])

    print(f"✅ {len(candles)} candles salvos em {CSV_PATH}")
else:
    print("❌ Falha ao obter candles. Resposta da API:")
    print(data)