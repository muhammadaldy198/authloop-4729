# SPDX-License-Identifier: MIT
"""Put the contest line where the grader looks for it."""

import os

LINE_TO_WRITE = "NO_INTERNET: the Wi-Fi says connected and the internet is still gone."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(LINE_TO_WRITE + "\n")


if __name__ == "__main__":
    main()
