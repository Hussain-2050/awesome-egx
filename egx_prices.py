#!/usr/bin/env python3
"""EGX prices — أسعار البورصة المصرية.

Fetches end-of-day prices for Egyptian Exchange stocks and the EGX 30 index
from Yahoo Finance's public chart API (v8). No API key needed, no account,
just plain HTTP requests.

    python egx_prices.py                  # default watchlist + EGX 30 index
    python egx_prices.py --index          # EGX 30 index only
    python egx_prices.py --symbols COMI.CA TMGH.CA
    python egx_prices.py --from-csv my_prices.csv   # offline mode
    python egx_prices.py --json           # machine-readable output

Data source & limits (read before trusting the numbers):
  * End-of-day data only. Prices are the LAST COMPLETED EGX session
    (EGX trades Sunday-Thursday), not live intraday prices.
  * Source is Yahoo Finance's UNOFFICIAL chart API: free and keyless, but
    with no SLA — Yahoo may throttle it, change it, or drop coverage.
  * The index is available as ^CASE30 only (EGX 30). EGX 70 / EGX 100 are
    not carried by Yahoo under any symbol.
  * Yahoo's `regularMarketPrice` metadata is STALE (frozen since Jul 2024);
    this script ignores it and reads the last non-null daily bar close.
  * If Yahoo is unreachable, use --from-csv with your own CSV file
    (columns: symbol,close,date[,volume]) — the script never invents data
    and never prints a stale price as if it were today's.

Exit codes: 0 = at least one symbol returned fresh data,
            2 = no fresh data for any symbol.
"""

import argparse
import csv
import json
import sys
import time

try:
    import requests
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "error: the 'requests' library is required.\n"
        "Install it with: pip install -r requirements.txt\n"
    )
    sys.exit(2)

YAHOO_CHART_URL = "https://query2.finance.yahoo.com/v8/finance/chart/{symbol}"
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}

# Default watchlist: Yahoo symbol -> Arabic/English display name.
DEFAULT_SYMBOLS = {
    "COMI.CA": "البنك التجاري الدولي (CIB)",
    "TMGH.CA": "طلعت مصطفى القابضة",
    "EAST.CA": "الشرقية للدخان (Eastern)",
    "FWRY.CA": "فوري (Fawry)",
    "ETEL.CA": "المصرية للاتصالات",
    "HRHO.CA": "إي إف جي هيرميس (EFG Hermes)",
}
INDEX_SYMBOL = "^CASE30"  # EGX 30 on Yahoo (NOT ^EGX30 — that symbol is delisted there)
INDEX_NAME = "مؤشر EGX 30"


def fetch_symbol(symbol, timeout=20, retries=1):
    """Fetch the last non-null daily close for one Yahoo symbol.

    Returns a dict with price/date/volume/previous close, or None if the
    symbol could not be fetched or has no usable bars.
    """
    params = {"range": "5d", "interval": "1d"}
    last_error = None
    for attempt in range(retries + 1):
        try:
            resp = requests.get(
                YAHOO_CHART_URL.format(symbol=symbol),
                params=params,
                headers=HEADERS,
                timeout=timeout,
            )
            resp.raise_for_status()
            payload = resp.json()
            break
        except (requests.RequestException, ValueError) as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(2)
            continue
    else:  # pragma: no cover - all attempts failed
        sys.stderr.write(f"  ! {symbol}: request failed ({last_error})\n")
        return None

    try:
        result = payload["chart"]["result"][0]
        timestamps = result["timestamp"]
        closes = result["indicators"]["quote"][0]["close"]
        volumes = result["indicators"]["quote"][0].get("volume") or [None] * len(closes)
    except (KeyError, IndexError, TypeError):
        sys.stderr.write(f"  ! {symbol}: unexpected response shape from Yahoo\n")
        return None

    # Walk backwards: today's bar is a null placeholder until the session
    # closes, and a just-finished session's bar may populate with a delay.
    bars = [
        (ts, close, vol)
        for ts, close, vol in zip(timestamps, closes, volumes)
        if close is not None
    ]
    if not bars:
        sys.stderr.write(f"  ! {symbol}: no closing price in the last 5 sessions\n")
        return None

    last_ts, last_close, last_vol = bars[-1]
    prev_close = bars[-2][1] if len(bars) >= 2 else None
    date_str = time.strftime("%Y-%m-%d", time.gmtime(last_ts))
    change = None
    if prev_close:
        change = (last_close - prev_close) / prev_close * 100.0
    return {
        "symbol": symbol,
        "price": round(float(last_close), 2),
        "date": date_str,
        "previous_close": round(float(prev_close), 2) if prev_close else None,
        "change_pct": round(change, 2) if change is not None else None,
        "volume": int(last_vol) if last_vol else None,
    }


def read_csv(path):
    """Offline mode: read prices from a user-supplied CSV file.

    Expected columns: symbol,close,date[,volume]
    """
    rows = []
    try:
        with open(path, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                try:
                    rows.append(
                        {
                            "symbol": row["symbol"].strip(),
                            "price": round(float(row["close"]), 2),
                            "date": row["date"].strip(),
                            "previous_close": None,
                            "change_pct": None,
                            "volume": int(float(row["volume"])) if row.get("volume") else None,
                        }
                    )
                except (KeyError, ValueError, AttributeError, TypeError):
                    sys.stderr.write(f"  ! skipping bad CSV row: {row}\n")
    except OSError as exc:
        sys.stderr.write(f"error: cannot read CSV file: {exc}\n")
        sys.exit(2)
    return rows


def print_table(rows, names):
    print(f"{'الرمز':<10} {'السهم / المؤشر':<32} {'آخر إغلاق':>12} {'بتاريخ':>11} {'التغير %':>9} {'حجم التداول':>14}")
    print("-" * 96)
    for row in rows:
        change = f"{row['change_pct']:+.2f}%" if row["change_pct"] is not None else "—"
        volume = f"{row['volume']:,}" if row["volume"] else "—"
        print(
            f"{row['symbol']:<10} {names.get(row['symbol'], row['symbol']):<32} "
            f"{row['price']:>12,.2f} {row['date']:>11} {change:>9} {volume:>14}"
        )
    print("-" * 96)
    print("الأسعار آخر إغلاق يومي متاح من Yahoo (انظر عمود التاريخ) — ليست أسعارًا لحظية،")
    print("ما عدا صف المؤشر أثناء الجلسة فقد يعكس قيمته اللحظية؛ وياهو لا يحتفظ بتاريخ للمؤشر.")
    print("البورصة تعمل الأحد–الخميس.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="أسعار البورصة المصرية (إغلاق آخر جلسة) — EGX end-of-day prices."
    )
    parser.add_argument("--symbols", nargs="+", help="Yahoo symbols, e.g. COMI.CA TMGH.CA")
    parser.add_argument("--index", action="store_true", help="EGX 30 index only (^CASE30)")
    parser.add_argument("--from-csv", metavar="FILE", help="offline mode: read prices from a CSV file")
    parser.add_argument("--json", action="store_true", help="print results as JSON")
    parser.add_argument("--timeout", type=int, default=20, help="request timeout in seconds (default 20)")
    args = parser.parse_args(argv)

    if args.from_csv:
        rows = read_csv(args.from_csv)
        names = {}
    elif args.index:
        symbols = [INDEX_SYMBOL]
        names = {INDEX_SYMBOL: INDEX_NAME}
        rows = []
        for symbol in symbols:
            row = fetch_symbol(symbol, timeout=args.timeout)
            if row:
                rows.append(row)
    else:
        # Default run: index + watchlist. Explicit --symbols: exactly those symbols.
        if args.symbols:
            symbols = args.symbols
            fetch_list = symbols
        else:
            symbols = list(DEFAULT_SYMBOLS)
            fetch_list = [INDEX_SYMBOL] + symbols
        names = dict(DEFAULT_SYMBOLS)
        names[INDEX_SYMBOL] = INDEX_NAME
        rows = []
        for symbol in fetch_list:
            row = fetch_symbol(symbol, timeout=args.timeout)
            if row:
                rows.append(row)
            time.sleep(1)  # be polite to Yahoo's unofficial API

    if not rows:
        sys.stderr.write(
            "error: no fresh price data for any symbol.\n"
            "Yahoo Finance may be unreachable right now — try again later, "
            "or use --from-csv with your own price file.\n"
        )
        return 2

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        print_table(rows, names)
    return 0


if __name__ == "__main__":
    sys.exit(main())
