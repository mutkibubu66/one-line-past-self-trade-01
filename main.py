"""One Line to Your Past Self Before That Trade.

Writes exactly ONE line addressed to my past self, moments before
that trade — the warning that would have saved me — to
/output/entry.txt.

Gate (per the kit brief): one line, 1 to 200 characters, UTF-8, not
only white space. On top of the kit gate, the line must speak to a
specific trade: the coin (SOL), the leverage (25x), the hour
(3 a.m.), and the mistake (mistaking sleep deprivation for
conviction) — specific beats generic, and it must name the
liquidation price waiting at the end of it.
"""

import os

LINE = (
    "Past me, don't 25x-long SOL at 3 a.m. — that 'conviction' is "
    "just sleep deprivation with a liquidation price."
)


def main() -> None:
    text = LINE
    # Gate: exactly one line, 1 to 200 characters, not only white
    # space, UTF-8.
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must be exactly one line"
    text.encode("utf-8")
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the line must speak to a specific trade — the coin, the
    # leverage, the hour, the mistake, and the liquidation price.
    # If any of these is edited away, the line stops being about
    # that trade.
    assert "Past me" in text, "entry must address my past self"
    assert "25x" in text, "entry must name the leverage"
    assert "SOL" in text, "entry must name the coin"
    assert "3 a.m." in text, "entry must name the hour"
    assert "sleep deprivation" in text, "entry must name the mistake"
    assert "liquidation price" in text, "entry must name what waits"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"
    print(text)


if __name__ == "__main__":
    main()
