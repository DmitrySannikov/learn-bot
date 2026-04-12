"""Shared utilities for reminder handlers."""

from __future__ import annotations


def parse_hhmm(text: str) -> str | None:
    """Validate and normalise a HH:MM string.

    Returns the zero-padded ``"HH:MM"`` string on success, or ``None`` if the
    input is not a valid 24-hour clock time.
    """
    parts = text.strip().split(":")
    if (
        len(parts) == 2
        and parts[0].isdigit()
        and parts[1].isdigit()
        and 0 <= int(parts[0]) <= 23
        and 0 <= int(parts[1]) <= 59
    ):
        return f"{int(parts[0]):02d}:{int(parts[1]):02d}"
    return None
