# SPDX-License-Identifier: MIT
"""Emit the error-message line into the sandbox output slot."""

from pathlib import Path

ENTRY_DESTINATION = Path("/output") / "entry.txt"
MESSAGE_TEXT = "NO_INTERNET: the Wi-Fi says connected and the internet is still gone."


def put_entry() -> None:
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(MESSAGE_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    put_entry()
