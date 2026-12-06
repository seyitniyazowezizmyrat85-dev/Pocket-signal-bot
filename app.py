import os
import math
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")
API_KEY = os.getenv("TWELVE_DATA_API_KEY", "").strip()
BASE = "https://api.twelvedata.com"

@app.get("/")
def index():
    return send_from_directory("static", "index.html")

@app.get("/api/candles")
def candles():
    if not API_KEY:
        return jsonify({"error": "TWELVE_DATA_API_KEY sazlanmady. README boýunça API açaryny goşuň."}), 503
    symbol = request.args.get("symbol", "EUR/USD").upper()
    interval = request.args.get("interval", "1min")
    allowed_symbols = {"EUR/USD", "GBP/USD", "USD/JPY", "AUD/USD", "EUR/JPY", "USD/CHF", "NZD/USD", "GBP/JPY"}
    allowed_intervals = {"1min", "5min", "15min"}
    if symbol not in allowed_symbols or interval not in allowed_intervals:
        return jsonify({"error": "Jübüt ýa-da timeframe goldanylmaýar."}), 400
    try:
        resp = requests.get(
            f"{BASE}/time_series",
            params={"symbol": symbol, "interval": interval, "outputsize": 100, "apikey": API_KEY, "format": "JSON"},
            timeout=15
        )
        data = resp.json()
        if resp.status_code != 200 or "values" not in data:
            return jsonify({"error": data.get("message", data.get("status", "Market data ýalňyşlygy")), "provider": "Twelve Data"}), 502
        values = list(reversed(data["values"]))
        parsed = []
        for v in values:
            parsed.append({
                "datetime": v["datetime"],
                "open": float(v["open"]),
                "high": float(v["high"]),
                "low": float(v["low"]),
                "close": float(v["close"])
            })
        return jsonify({"symbol": symbol, "interval": interval, "values": parsed,
                        "provider": "Twelve Data", "last_updated": data.get("meta", {}).get("type", "time_series")})
    except requests.RequestException:
        return jsonify({"error": "Twelve Data serwerine birikdirip bolmady. Interneti barlaň."}), 502

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "api_key_configured": bool(API_KEY)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")), debug=False)
