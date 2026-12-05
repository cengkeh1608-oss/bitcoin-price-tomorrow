import os

# Bitcoin Price Tomorrow: one number, one reason.
# Call: Binance BTC/USDT daily close, 00:00 UTC on 7 Dec 2026.
# Derivation (Coinbase readings, 2026-12-05T16:33Z): Saturday's second flush
# leg ran $45,340 -> $40,810.66 ($4,529.34); 61.8% back = $43,609.8.
# Capitulation hours: 10,961.9 BTC (Dec 4 23:00Z, 27.4x median hourly volume)
# and 5,084.0 BTC (Dec 5 12:00Z, 12.7x) mark the forced sellers as done.
ENTRY = (
    "$43,610 at the 00:00 UTC close on 7 Dec. "
    "That is 61.8% back of Saturday's $4,529 flush leg, "
    "and two capitulation hours (10,962 BTC, then 5,084 BTC) "
    "say the forced sellers are done."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
