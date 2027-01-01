#!/usr/bin/env python3
"""Compute common technical indicators from an OHLCV CSV with the standard library only.

Input : CSV with header date,open,high,low,close,volume (column names are matched
        case-insensitively; an optional `adj_close` column is ignored).
Usage : python3 indicators.py prices.csv [--json]
Output: one row per bar with the indicators that have enough history, plus a
        summary block (latest values, period return, max drawdown, ATR percent).
Every value is computed from the rows you pass in; nothing is fetched or guessed.
"""

import argparse
import csv
import json
import math
import sys


def read_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        fields = {name.strip().lower(): name for name in reader.fieldnames or []}
        required = ["date", "open", "high", "low", "close", "volume"]
        missing = [name for name in required if name not in fields]
        if missing:
            raise SystemExit(f"CSV is missing column(s): {', '.join(missing)}")
        for raw in reader:
            rows.append(
                {
                    "date": raw[fields["date"]].strip(),
                    "open": float(raw[fields["open"]]),
                    "high": float(raw[fields["high"]]),
                    "low": float(raw[fields["low"]]),
                    "close": float(raw[fields["close"]]),
                    "volume": float(raw[fields["volume"]]),
                }
            )
    if len(rows) < 2:
        raise SystemExit("need at least 2 rows to compute anything")
    rows.sort(key=lambda row: row["date"])
    return rows


def sma(values, window):
    out = [None] * len(values)
    running = 0.0
    for index, value in enumerate(values):
        running += value
        if index >= window:
            running -= values[index - window]
        if index >= window - 1:
            out[index] = running / window
    return out


def ema(values, window):
    """Exponential moving average seeded with the SMA of the first full window."""
    out = [None] * len(values)
    if len(values) < window:
        return out
    seed = sum(values[:window]) / window
    out[window - 1] = seed
    multiplier = 2.0 / (window + 1)
    for index in range(window, len(values)):
        out[index] = (values[index] - out[index - 1]) * multiplier + out[index - 1]
    return out


def macd(closes, fast=12, slow=26, signal=9):
    ema_fast = ema(closes, fast)
    ema_slow = ema(closes, slow)
    line = [
        (ema_fast[i] - ema_slow[i]) if ema_fast[i] is not None and ema_slow[i] is not None else None
        for i in range(len(closes))
    ]
    first = next((i for i, value in enumerate(line) if value is not None), None)
    signal_line = [None] * len(closes)
    histogram = [None] * len(closes)
    if first is not None:
        tail = line[first:]
        smoothed = ema(tail, signal)
        for offset, value in enumerate(smoothed):
            signal_line[first + offset] = value
        for index in range(len(closes)):
            if line[index] is not None and signal_line[index] is not None:
                histogram[index] = line[index] - signal_line[index]
    return line, signal_line, histogram


def rsi(closes, window=14):
    """Wilder's RSI. Flat or rising-only stretches return 100, falling-only return 0."""
    out = [None] * len(closes)
    if len(closes) <= window:
        return out
    gains = []
    losses = []
    for index in range(1, len(closes)):
        change = closes[index] - closes[index - 1]
        gains.append(max(change, 0.0))
        losses.append(max(-change, 0.0))
    avg_gain = sum(gains[:window]) / window
    avg_loss = sum(losses[:window]) / window

    def value_from(average_gain, average_loss):
        if average_loss == 0:
            return 100.0 if average_gain > 0 else 50.0
        relative = average_gain / average_loss
        return 100.0 - 100.0 / (1.0 + relative)

    out[window] = value_from(avg_gain, avg_loss)
    for index in range(window + 1, len(closes)):
        gain = gains[index - 1]
        loss = losses[index - 1]
        avg_gain = (avg_gain * (window - 1) + gain) / window
        avg_loss = (avg_loss * (window - 1) + loss) / window
        out[index] = value_from(avg_gain, avg_loss)
    return out


def bollinger(closes, window=20, width=2.0):
    middle = sma(closes, window)
    upper = [None] * len(closes)
    lower = [None] * len(closes)
    for index, mean in enumerate(middle):
        if mean is None:
            continue
        window_values = closes[index - window + 1 : index + 1]
        variance = sum((value - mean) ** 2 for value in window_values) / window
        deviation = math.sqrt(variance)
        upper[index] = mean + width * deviation
        lower[index] = mean - width * deviation
    return upper, middle, lower


def atr(rows, window=14):
    """Wilder's ATR; the first value uses the simple mean of the first `window` true ranges."""
    true_ranges = []
    for index, row in enumerate(rows):
        if index == 0:
            true_ranges.append(row["high"] - row["low"])
            continue
        previous_close = rows[index - 1]["close"]
        true_ranges.append(
            max(
                row["high"] - row["low"],
                abs(row["high"] - previous_close),
                abs(row["low"] - previous_close),
            )
        )
    out = [None] * len(rows)
    if len(rows) < window:
        return out
    current = sum(true_ranges[:window]) / window
    out[window - 1] = current
    for index in range(window, len(rows)):
        current = (current * (window - 1) + true_ranges[index]) / window
        out[index] = current
    return out


def round_or_none(value, digits=4):
    return None if value is None else round(value, digits)


def build(rows):
    closes = [row["close"] for row in rows]
    volumes = [row["volume"] for row in rows]
    sma20 = sma(closes, 20)
    sma60 = sma(closes, 60)
    ema12 = ema(closes, 12)
    ema26 = ema(closes, 26)
    macd_line, macd_signal, macd_hist = macd(closes)
    rsi14 = rsi(closes, 14)
    boll_upper, boll_mid, boll_lower = bollinger(closes, 20, 2.0)
    atr14 = atr(rows, 14)
    volume_ma5 = sma(volumes, 5)
    volume_ma20 = sma(volumes, 20)

    table = []
    for index, row in enumerate(rows):
        table.append(
            {
                "date": row["date"],
                "close": round(row["close"], 4),
                "sma20": round_or_none(sma20[index]),
                "sma60": round_or_none(sma60[index]),
                "ema12": round_or_none(ema12[index]),
                "ema26": round_or_none(ema26[index]),
                "macd": round_or_none(macd_line[index]),
                "macd_signal": round_or_none(macd_signal[index]),
                "macd_hist": round_or_none(macd_hist[index]),
                "rsi14": round_or_none(rsi14[index], 2),
                "boll_upper": round_or_none(boll_upper[index]),
                "boll_mid": round_or_none(boll_mid[index]),
                "boll_lower": round_or_none(boll_lower[index]),
                "atr14": round_or_none(atr14[index]),
                "volume": row["volume"],
                "volume_ma5": round_or_none(volume_ma5[index], 2),
                "volume_ma20": round_or_none(volume_ma20[index], 2),
            }
        )

    highs = [row["high"] for row in rows]
    lows = [row["low"] for row in rows]
    running_peak = closes[0]
    max_drawdown = 0.0
    for close in closes:
        running_peak = max(running_peak, close)
        max_drawdown = min(max_drawdown, close / running_peak - 1.0)

    last = table[-1]
    summary = {
        "bars": len(rows),
        "first_date": rows[0]["date"],
        "last_date": rows[-1]["date"],
        "period_return_pct": round((closes[-1] / closes[0] - 1.0) * 100, 2),
        "max_drawdown_pct": round(max_drawdown * 100, 2),
        "period_high": round(max(highs), 4),
        "period_low": round(min(lows), 4),
        "latest_close": last["close"],
        "latest_rsi14": last["rsi14"],
        "latest_macd_hist": last["macd_hist"],
        "latest_atr14": last["atr14"],
        "atr_pct_of_close": (
            round(last["atr14"] / last["close"] * 100, 2)
            if last["atr14"] is not None and last["close"]
            else None
        ),
        "volume_ratio_5_to_20": (
            round(last["volume_ma5"] / last["volume_ma20"], 3)
            if last["volume_ma5"] is not None and last["volume_ma20"]
            else None
        ),
    }
    return table, summary


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--json", action="store_true", help="emit JSON instead of a text table")
    args = parser.parse_args(argv)

    rows = read_rows(args.csv_path)
    table, summary = build(rows)

    if args.json:
        print(json.dumps({"summary": summary, "rows": table}, ensure_ascii=False, indent=2))
        return 0

    columns = [
        "date", "close", "sma20", "sma60", "macd", "macd_signal", "macd_hist",
        "rsi14", "boll_upper", "boll_lower", "atr14", "volume_ma5", "volume_ma20",
    ]
    print("\t".join(columns))
    for row in table:
        print("\t".join("" if row[name] is None else str(row[name]) for name in columns))
    print()
    for key, value in summary.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
