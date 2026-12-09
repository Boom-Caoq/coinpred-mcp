"""Fetch a Coinpred Signal Lab analysis and the latest candles.

Usage:
    pip install requests
    export COINPRED_API_KEY=cpk_YOUR_KEY
    python signal_lab.py BTCUSDT 1h
"""
import os
import sys

import requests

BASE = "https://coinpred.com/api/v1"


def get(path, **params):
    key = os.environ.get("COINPRED_API_KEY")
    if not key:
        sys.exit("Set COINPRED_API_KEY first (create one at https://coinpred.com/developers/)")
    r = requests.get(BASE + path, params=params, headers={"Authorization": f"Bearer {key}"}, timeout=30)
    r.raise_for_status()
    return r.json()


def main():
    symbol = sys.argv[1] if len(sys.argv) > 1 else "BTCUSDT"
    interval = sys.argv[2] if len(sys.argv) > 2 else "1h"

    analysis = get("/signal-lab/analysis", symbol=symbol, interval=interval)
    ensemble = analysis.get("ensemble", {})
    print(f"{symbol} {interval}")
    print(f"  verdict:    {ensemble.get('verdict')}")
    print(f"  pUp:        {ensemble.get('pUp')}")
    print(f"  confidence: {ensemble.get('confidence')}")

    candles = get("/markets/klines", symbol=symbol, interval=interval, limit=10).get("candles", [])[-5:]
    print(f"  last {len(candles)} closes: {[c.get('close') for c in candles]}")


if __name__ == "__main__":
    main()
