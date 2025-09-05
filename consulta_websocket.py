import websocket
import json
import time
import hmac
import hashlib
import base64
import secrets

# === SUAS CREDENCIAIS DE TESTNET ===
KEY = "Vfvo+dxDJGy1OiQ1SEQaHbgG+ZWv+qsuyTdnbwzUM6o="
SECRET = "EuKNkFnIqC+LvOhHMx8r5KFP2O8Nu6aXvFvprvZOTePdWDIfUMkMVvDQhr/y7WCPeADw7dQYHB6nzgBEWpB1eQ=="
PASSPHRASE = "961ja27e7j45bVfvo+dxDJGy1OiQ1SEQaHbgG+ZWv+qsuyTdnbwzUM6o="
ENDPOINT = "wss://api.testnet4.lnmarkets.com/ws"

def __init__(self, **options):
        super().__init__(**options)
    
def on_open(self, ws):
        print("Opened connection")
        self.subscribe([
        'futures:btc_usd:last-price',
        'futures:btc_usd:index'
    ])

options = {
  'key': 'Vfvo+dxDJGy1OiQ1SEQaHbgG+ZWv+qsuyTdnbwzUM6o=', 
  'secret': 'EuKNkFnIqC+LvOhHMx8r5KFP2O8Nu6aXvFvprvZOTePdWDIfUMkMVvDQhr/y7WCPeADw7dQYHB6nzgBEWpB1eQ==', 
  'passphrase': '961ja27e7j45b'
}

# Adicione a definição ou importação de lnmarkets antes de usar
# Exemplo: importando uma biblioteca fictícia chamada lnmarkets
# from lnmarkets import LNMarkets
# lnmarkets = LNMarkets(**options)

# Ou defina lnmarkets como um objeto de exemplo para evitar erro
class LNMarkets:
    def connect(self):
        print("Conectando ao LNMarkets...")
