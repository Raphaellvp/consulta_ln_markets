from lnmarkets import rest
import time
import json
import os

class BTCPriceTracker:
    def __init__(self):
        # SUAS CHAVES API (MANTENHA-AS SEGURAS!)
        self.key = "Vfvo+dxDJGy1OiQ1SEQaHbgG+ZWv+qsuyTdnbwzUM6o="
        self.secret = "EuKNkFnIqC+LvOhHMx8r5KFP2O8Nu6aXvFvprvZOTePdWDIfUMkMVvDQhr/y7WCPeADw7dQYHB6nzgBEWpB1eQ=="
        self.passphrase = "961ja27e7j45b"
        
        self.client = rest.LNMarketsRest(
            key=self.key,
            secret=self.secret,
            passphrase=self.passphrase,
            network='mainnet'
        )
        self.previous_index = None
    
    def get_btc_price(self):
        """Obtém o preço do BTC"""
        try:
            ticker = self.client.futures_get_ticker()
            
            if isinstance(ticker, str):
                ticker = json.loads(ticker)
            
            if isinstance(ticker, dict) and 'index' in ticker:
                return {
                    'index': ticker['index'],
                    'last_price': ticker.get('lastPrice'),
                    'ask': ticker.get('askPrice'),
                    'bid': ticker.get('bidPrice'),
                    'spread': abs(ticker.get('askPrice', 0) - ticker.get('bidPrice', 0))
                }
            return None
                
        except Exception as e:
            print(f"Erro: {e}")
            return None

    def get_trend_emoji(self, current_index):
        """Retorna emoji de tendência"""
        if self.previous_index is None:
            self.previous_index = current_index
            return "⚪"
        
        if current_index > self.previous_index:
            trend = "🟢"
        elif current_index < self.previous_index:
            trend = "🔴"
        else:
            trend = "🟡"
        
        self.previous_index = current_index
        return trend

    def show_multiline_realtime(self, update_interval=2):
        """Mostra múltiplas linhas, cada uma atualizando no mesmo lugar"""
        print("=== BTC PRICE MONITOR ===")
        print("Pressione Ctrl+C para parar\n")
        
        # Linhas fixas de cabeçalho
        print("INDEX PRICE:")
        print("LAST PRICE:") 
        print("ORDER BOOK:")
        print("SPREAD:")
        print("TIME:")
        
        # Move o cursor para o início das linhas de dados
        lines_to_move_up = 5
        for _ in range(lines_to_move_up):
            print("\033[F", end="")  # Move cursor up one line
        
        try:
            while True:
                price_data = self.get_btc_price()
                
                if price_data:
                    trend = self.get_trend_emoji(price_data['index'])
                    
                    # Atualiza cada linha individualmente
                    # Linha 1: Index Price
                    print(f"\r\033[K{trend} ${price_data['index']:,.2f}", end="")
                    
                    # Move para linha 2: Last Price
                    print(f"\n\033[K📊 ${price_data['last_price']:,.2f}", end="")
                    
                    # Move para linha 3: Order Book
                    print(f"\n\033[K💰 Ask: ${price_data['ask']:,.2f} | Bid: ${price_data['bid']:,.2f}", end="")
                    
                    # Move para linha 4: Spread
                    print(f"\n\033[K📏 ${price_data['spread']:,.2f}", end="")
                    
                    # Move para linha 5: Time
                    print(f"\n\033[K🕒 {time.strftime('%H:%M:%S')}", end="")
                    
                    # Move o cursor de volta para o início da primeira linha de dados
                    for _ in range(4):  # Move up 4 lines
                        print("\033[F", end="")
                    
                time.sleep(update_interval)
                
        except KeyboardInterrupt:
            # Move o cursor para baixo após parar
            for _ in range(5):
                print()
            print("\n⏹️  Monitoramento encerrado.")

# Versão alternativa mais simples para Windows
    def show_multiline_simple(self, update_interval=2):
        """Versão simplificada para Windows"""
        print("=== BTC PRICE MONITOR ===")
        print("Pressione Ctrl+C para parar\n")
        
        try:
            while True:
                # Limpa as linhas anteriores
                print("\n" * 5, end="")
                print("\033[6A", end="")  # Move cursor up 6 lines
                
                price_data = self.get_btc_price()
                
                if price_data:
                    trend = self.get_trend_emoji(price_data['index'])
                    
                    print(f"\r{trend} INDEX:    ${price_data['index']:,.2f}")
                    print(f"📊 LAST:     ${price_data['last_price']:,.2f}")
                    print(f"💰 ASK:      ${price_data['ask']:,.2f}")
                    print(f"💰 BID:      ${price_data['bid']:,.2f}") 
                    print(f"📏 SPREAD:   ${price_data['spread']:,.2f}")
                    print(f"🕒 TIME:     {time.strftime('%H:%M:%S')}")
                    
                    # Move cursor para o início para sobrescrever
                    print("\033[6A", end="")
                    
                time.sleep(update_interval)
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Monitoramento encerrado.")

# Uso
if __name__ == "__main__":
    tracker = BTCPriceTracker()
    
    print("Iniciando monitoramento BTC...")
    print("Cada linha será atualizada no mesmo lugar")
    time.sleep(2)
    
    # Tenta o modo avançado, se falhar usa o simples
    try:
        tracker.show_multiline_realtime(update_interval=2)
    except:
        tracker.show_multiline_simple(update_interval=2)