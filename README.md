# Market Data Collector

Projeto em **Python** para coleta de dados de mercado utilizando integração com API, com foco em captura de candles para estudos, análises e treinamento de modelos.

O sistema realiza a obtenção de candles via **requisição HTTP** e também via **WebSocket**, salvando os dados em arquivo CSV para posterior processamento.

---

## Tecnologias utilizadas

- Python
- Requests
- WebSocket
- CSV
- Integração com API
- Manipulação de arquivos

---

## Funcionalidades

- Coleta de candles via HTTP
- Coleta de candles via WebSocket
- Exportação de dados para CSV
- Configuração de ativo, intervalo e quantidade de candles
- Base para treinamento de modelos e análises de mercado

---

## Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de estudar:

- Consumo de APIs em Python
- Comunicação em tempo real com WebSocket
- Coleta e armazenamento de dados de mercado
- Preparação de dados para análises e treinamento de modelos

---

## Estrutura esperada

- `http_collector.py` — coleta de candles via HTTP
- `websocket_collector.py` — coleta de candles via WebSocket
- `data/` — diretório de saída com os arquivos CSV
- `README.md` — documentação do projeto

---

## Como executar

1. Clone o repositório
2. Instale as dependências:

```bash
pip install requests websocket-client