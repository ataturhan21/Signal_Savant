# What is proven

Each claim this project makes, with its proof. The tests are in [`tests/`](https://github.com/ataturhan21/Signal_Savant/tree/main/tests), and [GitHub Actions](https://github.com/ataturhan21/Signal_Savant/actions/workflows/regression.yml) runs them with a fake exchange. "Start run" is `./start.sh`, whose output is on the [demo page](index.md).

| Claim | Proof | State |
| --- | --- | --- |
| A fresh clone calculates a signal and draws the chart with 1 command | Start run; the `start` job in GitHub Actions repeats it | proven |
| 5-minute candles become 1-hour candles with a VPR value | Start run: 60 hours | proven |
| The short download gives the same result as the full history | `test_recent_window.py`: `test_recent_window_matches_full_history` | proven |
| The default settings need 1 page of candles | `test_recent_window.py`: `test_default_config_fits_in_one_page` | proven |
| A network failure is tried again, at most 3 times | `test_market_data.py`: `test_transient_failure_retries_same_page`, `test_network_retries_are_bounded` | proven |
| A download that does not move forward stops with an error | `test_market_data.py`: `test_rejects_non_advancing_page` | proven |
| An empty market gives a clear error | `test_market_data.py`: `test_empty_signal_history_has_actionable_error` | proven |
| A VPR that cannot be calculated has a readable text | `test_market_data.py`: `test_undefined_vpr_caption_is_readable` | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| The signals predict a price move | A test on market data, compared with guessing | not proven |
| The bot answers `/signal` in Telegram today | A recorded run with a bot token. `aiogram` 2.5 is an old version | not proven |
| Downloads from Binance work today | A recorded download. Access also depends on your country | not proven |
| Scheduled signals | `start_scheduler()` is never called, so nothing is sent on a schedule | not proven |
