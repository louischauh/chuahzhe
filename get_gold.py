import requests
def fetch_gold():
    url = "https://api.binance.com/api/v3/ticker/price?symbol=PAXGUSDT"
    r = requests.get(url, timeout=10)
    if r.status_code == 200:
        price = r.json().get("price")
        print(f"最新现货黄金 (PAXGUSDT) 价格: ${float(price):.2f}")
if __name__ == "__main__":
    fetch_gold()