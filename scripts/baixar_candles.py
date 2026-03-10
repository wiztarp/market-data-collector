import websocket
import json
import csv
import os

# Seu token da Deriv aqui
TOKEN = 'SEUTOKENAQUI'  # Ex: dapi_1kdl3...etc

# Configurações
ATIVO = 'R_100'  # Pode trocar por Volatility 75, etc.
GRANULARITY = 60  # 60 = 1 minuto
CANDLE_COUNT = 100  # Quantidade de candles a puxar

# Caminho para salvar o CSV
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)
CSV_PATH = os.path.join(DATA_DIR, 'candles.csv')


def on_message(ws, message):
    print("📩 Resposta recebida da API")
    data = json.loads(message)

    if 'candles' in data.get('history', {}):
        candles = data['history']['candles']

        with open(CSV_PATH, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['epoch', 'open', 'high', 'low', 'close'])
            for c in candles:
                writer.writerow([c['epoch'], c['open'], c['high'], c['low'], c['close']])

        print(f"✅ {len(candles)} candles salvos em {CSV_PATH}")
        ws.close()
    else:
        print("⚠️ Não recebi candles. Resposta da API:")
        print(data)


def on_open(ws):
    print("🔌 Conexão aberta. Autenticando...")
    ws.send(json.dumps({"authorize": TOKEN}))
    print("🧠 Enviando solicitação de candles...")
    ws.send(json.dumps({
        "ticks_history": ATIVO,
        "adjust_start_time": 1,
        "count": CANDLE_COUNT,
        "granularity": GRANULARITY,
        "style": "candles",
        "end": "latest"
    }))


def on_error(ws, error):
    print(f"❌ Erro na conexão: {error}")

def on_close(ws, close_status_code, close_msg):
    print("🔌 Conexão encerrada")

import websocket
websocket.setdefaulttimeout(10)
# Conexão WebSocket
ws = websocket.WebSocketApp(
    "wss://ws.deriv.com/websockets/v3?app_id=1089",
    on_open=on_open,
    on_message=on_message,
    on_error=on_error,
    on_close=on_close
)

if __name__ == '__main__':
    print("🔄 Iniciando conexão com a Deriv WebSocket...")
    ws.run_forever()