#!/usr/bin/env python3
"""BTC Tomorrow one-line call: writes the sentence to /output/entry.txt.

Sources accessed 2026-12-11 (evidence.md): Deribit Dec 12 daily expiry
2026-12-12 08:00 UTC puts $73.3M vs calls $23.7M, put/call OI 3.10,
total $97.0M (PerpFinder, Deribit collected Dec 11 08:38 UTC); spot
$46,755 (Deribit via Xoomar, Dec 11 12:00 UTC). Calendar gap: next BLS
PPI Nov 2026 prints Dec 15 08:30 (BLS schedule).
"""
import os
import pathlib

TEXT = (
    "BTC/USD closes tomorrow at $46,900: Deribit's Dec 12 expiry sits "
    "put-heavy at $73.3M puts to $23.7M calls, pinning the close near spot."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    outdir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
