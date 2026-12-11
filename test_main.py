# SPDX-License-Identifier: MIT
"""Exercise the entrypoint and check the text it deposits."""

import subprocess
import sys

WANTED = "NO_INTERNET: the Wi-Fi says connected and the internet is still gone."


def run_it() -> str:
    done = subprocess.run(
        [sys.executable, "main.py"], check=True, capture_output=True, text=True
    )
    assert done.returncode == 0
    with open("/output/entry.txt", encoding="utf-8") as handle:
        return handle.read()


def verify() -> None:
    raw = run_it()
    rows = raw.split("\n")
    assert rows[-1] == "" and len(rows) == 2, "exactly one terminated line required"
    text = rows[0]
    assert text == WANTED, "shipped line changed"
    assert 1 <= len(text) <= 180, "outside the grader gate"
    assert text == text.strip() and text.strip(), "blank output"
    assert text.count(".") == 1, "must stay a single sentence"
    assert "!" not in text and "?" not in text, "no extra sentence marks"
    tokens = text.split()
    assert len(tokens) == 11, "expected eleven words"
    assert tokens[0] == "NO_INTERNET:", "code first"
    assert tokens[-1] == "gone.", "pivot word last"
    for stale in (
        "WI_FI_CONNECTED",
        "perfectly",
        "OUT_OF_SERVICE",
        "elevator",
        "brick wall",
        "password",
        "SYNC_COMPLETE",
        "RESTORE_COMPLETE",
        "mother's TV",
        "Budget_final_v2",
        "401:",
    ):
        assert stale not in text, f"stale fragment: {stale}"
    print(f"ok: {len(text)} chars, {len(tokens)} words, one sentence, pivot last")
    print(text)


if __name__ == "__main__":
    verify()
