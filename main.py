#!/usr/bin/env python3
"""
Fridge dating-profile emitter — final line.

The grader runs this file with stdin closed and reads entry.txt from
the output folder afterwards, so standard input plays no part here.
One job only: place the dating-profile line on disk exactly as
specified. Wording logic: the fridge vouches for its owner in
earnest, the evidence is countable and dated (soy-sauce packets, a
lone pickle, oat milk from a February date), and the dating-profile
punchline lands last, in one breath.
"""
import os
from pathlib import Path


def assemble_line() -> str:
    """Return the final single-line dating profile for the entry file."""
    opener = "I'm his fridge, and I vouch for him"
    evidence = (
        "23 soy-sauce packets, one pickle alone in a gallon jar, "
        "oat milk bought for a February date"
    )
    closer = "emotionally available, just past his best-by date."
    return f"{opener}: {evidence} — {closer}"


def resolve_target() -> Path:
    """Pick the destination entry file from the environment."""
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "")
    folder = Path(raw.strip()) if raw.strip() else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def ensure_within_gate(text: str) -> bytes:
    """Validate the text against the 1-200 character gate."""
    if not text or not text.strip():
        raise SystemExit("entry text must not be blank")
    if len(text) > 200:
        raise SystemExit("entry text exceeds the 200-character cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must stay on one line")
    return text.encode("utf-8")


def run() -> int:
    """Write the entry file and verify the bytes on disk."""
    payload = ensure_within_gate(assemble_line())
    destination = resolve_target()
    destination.write_bytes(payload)
    if destination.read_bytes() != payload:
        raise SystemExit("written entry does not match expected bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
