# Signal Savant: recorded run

This is the real output of 1 command, `./start.sh`. It runs the bot's own signal and chart code. Telegram and the exchange are not used.

**The prices are made up:** random numbers from a fixed seed. The numbers below show that the code works. They say nothing about a real market, and they are not financial advice.

![Candlestick chart of 60 made-up hours, with the volume/price ratio below it](chart.png)

```text
Made-up 5m candles from a fixed seed (not market data), turned into 60 candles of 1h
Hard to grow (VPR 60 or more): 14 hours
Hard to fall (VPR 40 or less): 15 hours
Last 3 hours
  2024-01-05 09:00  close  41473.74  VPR 35.646
  2024-01-05 10:00  close  41323.11  VPR 66.473
  2024-01-05 11:00  close  40914.16  VPR 67.639
Chart saved: output/chart.png
OK: 60 hours calculated and 1 chart drawn
```

VPR is the volume/price ratio: a number from 0 to 100 that compares the volume per price step in upward and downward moves.

## Run it yourself

```bash
git clone https://github.com/ataturhan21/Signal_Savant.git
cd Signal_Savant
./start.sh
```

It needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and an internet connection for the packages. The Telegram bot itself needs your own bot token: see the [README](https://github.com/ataturhan21/Signal_Savant#readme).

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/Signal_Savant)
