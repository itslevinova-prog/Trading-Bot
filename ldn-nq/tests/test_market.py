import sys
from pathlib import Path
import unittest
from unittest import mock

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import market  # noqa: E402


def frame(start, minutes):
    index = pd.date_range(pd.Timestamp(start, unit="s", tz="UTC"), periods=minutes, freq="1min")
    parts = {}
    for symbol in market.SYMBOLS.values():
        for field in ("Open", "High", "Low", "Close", "Adj Close", "Volume"):
            parts[(symbol, field)] = [100.0 + i for i in range(minutes)]
    return pd.DataFrame(parts, index=index)


class MarketTest(unittest.TestCase):
    def test_download_is_chunked_and_merged(self):
        now = 1_765_000_000
        start, end = now - 8 * 86_400, now - 8 * 86_400 + 600
        calls = []

        def fake(tickers, **kw):
            calls.append(kw)
            return frame(kw["start"].timestamp(), 10)

        with mock.patch.object(market.yf, "download", side_effect=fake):
            data = market.download(start, end, now)
        self.assertEqual(len(calls), 1)
        self.assertEqual(len(data["nq"]), 10)
        self.assertEqual(data["nq"][0][0], start)
        self.assertEqual(len(data["nq"][0]), 6)

        with mock.patch.object(market.yf, "download", side_effect=fake):
            market.download(now - 20 * 86_400, now, now)
        self.assertEqual(len(calls), 5)  # 20 days in 6-day chunks

    def test_period_fallback_only_without_bars(self):
        now = 1_765_000_000
        start = now - 86_400

        def fake(tickers, **kw):
            return frame(start - 300, 20) if "period" in kw else pd.DataFrame()

        with mock.patch.object(market.yf, "download", side_effect=fake):
            data = market.download(start, start + 600, now)
        self.assertEqual([bar[0] for bar in data["nq"]], [start + 60 * i for i in range(10)])
        self.assertEqual(len(data["es"]), 10)

    def test_empty_data_raises(self):
        with mock.patch.object(market.yf, "download", return_value=pd.DataFrame()):
            with self.assertRaises(market.MarketDataError):
                market.download(1000, 2000, 3000)


if __name__ == "__main__":
    unittest.main()
