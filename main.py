"""The Wi-Fi's own excuse for dropping the connection: a screaming
microwave next door, fourteen streaming devices, and one blinking
plastic box that never signed up to be anyone's support animal.
"""

import os

LINE = (
    "Sorry, I dropped you because the microwave next door was screaming, "
    "fourteen devices were streaming, and I am a blinking plastic box, "
    "not your emotional support animal."
)


def wifi_excuse() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 168 characters, in the router's voice


if __name__ == "__main__":
    wifi_excuse()
