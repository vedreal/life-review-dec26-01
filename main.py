"""Funniest One-Line Review of Your Own Life in 2026.

Writes the single entry line to /output/entry.txt (gate: UTF-8, 1-200 chars).
Stdlib only, deterministic, no network.
"""

import os

# Rewrite pass 1: parallel verbs (got promoted / got a raise), "ghosting"
# names the broken gym resolution, and "review:" makes the format explicit.
LINE = (
    "★★☆☆☆ 2026 review: AI got promoted, rent got a raise, "
    "my gym billed me for ghosting it, and I still auto-renewed for 2027."
)


def main() -> None:
    # Final pass: assert the gate (1-200 chars, non-blank) before writing,
    # and allow OUTPUT_DIR override for local testing.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


# Winning line, exact (see NOTES.md tournament):
# ★★☆☆☆ 2026 review: AI got promoted, rent got a raise, my gym billed me for ghosting it, and I still auto-renewed for 2027.


if __name__ == "__main__":
    main()
