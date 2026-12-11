# SPDX-License-Identifier: MIT
"""Write the single error-message line to the grader slot."""

import os

TEXT = "401: the password change was rejected because changing it required the old password."
SLOT = os.path.join(os.sep, "output", "entry.txt")


def deposit() -> None:
    folder = os.path.dirname(SLOT)
    os.makedirs(folder, exist_ok=True)
    with open(SLOT, "w", encoding="utf-8") as handle:
        handle.write(f"{TEXT}\n")


if __name__ == "__main__":
    deposit()
