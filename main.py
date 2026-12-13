"""Write the make.fun price-call contest entry to /output/entry.txt.

The call: BTC closes next Friday at $50,940.

Reasoning behind the number:
- Spot was near $47,800 on Dec 12, so the target implies a roughly 6.6% rise
  over the following week.
- The first positive weekly ETF flow arrives after nine consecutive down
  weeks (+$571M), a reversal of the persistent outflow streak.
- The dated Dec 18 Deribit expiry acts as the catalyst, with shorts crowded
  into an extreme-fear backdrop and potential for a squeeze into the close.
"""

import re
from pathlib import Path

ENTRY_TEXT = (
    "BTC closes next Friday at $50,940: the first weekly ETF inflow in nine "
    "weeks (+$571M) meets Dec 18 Deribit expiry with shorts crowded at extreme "
    "fear."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> bool:
    """Return True when text is a valid contest entry."""
    if not 1 <= len(text) <= 160:
        return False
    if not re.search(r"\$\d[\d,]*(?:\.\d+)?", text):
        return False
    return True


def main() -> None:
    if not validate(ENTRY_TEXT):
        raise ValueError("Entry text failed validation")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
