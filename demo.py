"""Run the bot's own signal and chart code on made-up prices, without Telegram and without an exchange.

A small fake exchange returns random 5-minute candles from a fixed seed. Everything after the download is the bot's
own code: resampling, the volume/price ratio (VPR), the signals and the chart picture.
"""

import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd

NOW = pd.Timestamp("2024-01-05T12:30:00Z")
STEP = 5 * 60 * 1000


class FakeExchange:
    rateLimit = 0
    has = {"fetchOHLCV": True}

    def __init__(self, options=None):
        rng = np.random.default_rng(11)
        self.end = int(NOW.timestamp() * 1000)
        times = np.arange(self.end - 1000 * STEP, self.end, STEP) // STEP * STEP
        close = 40000 * np.exp(np.cumsum(rng.normal(0, 0.0015, len(times))))
        opened = np.concatenate([[close[0]], close[:-1]])
        wick = close * rng.uniform(0, 0.001, len(times))
        volume = rng.uniform(5, 60, len(times))
        self.candles = [list(row) for row in zip(times.tolist(), opened, np.maximum(opened, close) + wick, np.minimum(opened, close) - wick, close, volume)]

    def parse8601(self, text):
        return int(pd.Timestamp(text).timestamp() * 1000)

    def milliseconds(self):
        return self.end

    def load_markets(self):
        return {}

    def fetch_ohlcv(self, symbol, timeframe, since, limit):
        return [candle for candle in self.candles if candle[0] >= since][:limit]


def main():
    sys.modules["ccxt"] = types.SimpleNamespace(binance=FakeExchange, NetworkError=ConnectionError)
    from config import create_config
    from utils import create_plot, format_vpr, get_signal

    config = create_config()
    data = get_signal(config, NOW)[:-1].copy()  # the bot also drops the unfinished last hour
    print(f"Made-up {config.timeframe_from} candles from a fixed seed (not market data), turned into {len(data)} candles of {config.timeframe_to}")
    print(f"Hard to grow (VPR {config.hard_to_grow_th} or more): {int(data.hard_to_grow.sum())} hours")
    print(f"Hard to fall (VPR {config.hard_to_fall_th} or less): {int(data.hard_to_fall.sum())} hours")
    print("Last 3 hours")
    for row in data.tail(3).itertuples():
        print(f"  {row.Date:%Y-%m-%d %H:%M}  close {row.Close:9.2f}  VPR {format_vpr(row.vpr)}")

    picture = create_plot(config, data)
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("output") / "chart.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(picture)
    print(f"Chart saved: {target.as_posix()}")

    if len(data) != config.data_horizon or not picture.startswith(b"\x89PNG") or not data.vpr.dropna().between(0, 100).all():
        sys.exit("FAILED: the signal table or the chart is wrong")
    print(f"OK: {len(data)} hours calculated and 1 chart drawn")


if __name__ == "__main__":
    main()
