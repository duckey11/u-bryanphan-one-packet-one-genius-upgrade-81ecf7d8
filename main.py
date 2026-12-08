"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Deterministic, stdlib only, no network, no secrets.
"""

import os

SENTENCE = (
    "Nutty brown butter whisked with white miso pours over the steaming "
    "noodles in a glossy amber sheen, finished with crackling garlic and "
    "bright scallion."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
