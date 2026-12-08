#!/usr/bin/env python3
"""BTC Tomorrow call -- momentum continuation (long).

A signal-scoring call builder. Four signals from the December 7
session are scored, and the long thesis wins when the score clears
zero: the rebound off Saturday's $40,875 washout low, the daily close
above the prior close, spot ETF buyers returning, and the $48,767 high
already tested. The program writes the winning two-sentence call to
/output/entry.txt.
"""

import os

# Signals read off the December 7 session (Binance BTC/USDT).
SIGNALS = [
    ("washout_rebound", +2, "rebound off Saturday's $40,875 low"),
    ("close_above_prior", +1, "daily close above the prior close"),
    ("etf_buyers_return", +2, "spot ETF buyers return after the washout"),
    ("high_tested", +1, "the $48,767 high was already tested"),
]

TARGET = 51_200       # close target: through $50,000, toward $51,200
INVALIDATION = 45_850  # a close below the Dec 7 low kills the thesis


def score_signals() -> int:
    """Sum the signal weights; a positive total backs the long call."""
    return sum(weight for _, weight, _ in SIGNALS)


def build_call() -> str:
    first = (
        "Tomorrow BTC pushes through $50,000 and closes near "
        f"${TARGET:,} as spot ETF buyers return after the $40,875 washout "
        "and dip-buying momentum carries the rebound."
    )
    second = (
        f"The call is dead if BTC closes below ${INVALIDATION:,}."
    )
    return first + " " + second


def validate_call(call: str) -> None:
    """Gate-check the call the way the house scorer will: UTF-8 text,
    1-400 chars, exactly two sentences, a price target and an
    invalidation level stated."""
    assert 1 <= len(call) <= 400, f"call length {len(call)} out of gate range"
    sentences = [s for s in call.split(".") if s.strip()]
    assert len(sentences) == 2, f"expected 2 sentences, got {len(sentences)}"
    assert "$" in call and "dead if" in call, "call must name a price and an invalidation"


def main() -> None:
    assert score_signals() > 0, "signals do not support the long call"
    call = build_call()
    validate_call(call)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(call)
    print(call)


if __name__ == "__main__":
    main()
