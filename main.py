#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast (1-280 characters) to
/output/entry.txt. Deterministic: no network, no randomness, no
time dependence — the forecast text is fixed in this file.

Forecast target: the Bitcoin close on 6 December 2026, the day after
entries close (5 December 2026, 14:20 UTC).

Reasoning, in brief:
- On 3 December 2026 Bitcoin flushed to an intraday low of $50,855,
  breaking the $60,000 support level on record spot-ETF outflows and
  an 11% single-day drop, with the market in extreme fear.
- Capitulation flushes like that exhaust sellers near the low: buyers
  defended the $52,000 area, so the next move is an oversold bounce,
  not a straight continuation down.
- The bounce stalls well under the broken $60,000 level, which flips
  from support to resistance, so the close lands near $55,000 — a
  modest recovery, not a reclaim of $60,000.
- Falsification: a close below the 3 December low of $50,855 proves
  the call wrong.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Bitcoin closes December 6 at $55,000. "
    "After the December 3 flush to $50,855 broke $60,000 support on record "
    "ETF outflows, sellers exhaust near $52,000 and an oversold bounce "
    "stalls under the broken $60,000 level. "
    "Wrong if BTC closes below $50,855."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    # The call must stay definite: one price, one date, one falsifier.
    for required in ("$55,000", "December 6", "$50,855"):
        if required not in text:
            raise SystemExit(f"entry lost required fragment: {required}")
    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
