"""One Sentence to Grow AgentQuest.

Writes a single growth idea (one sentence) to /output/entry.txt.

The sentence proposes a dated daily badge for morning check-ins:
a fresh mint every morning, and a daily deadline that pulls the
day's first check-in earlier instead of letting it drift to night.

Deterministic: the output is a fixed string, byte-identical on
every run. No input is read. No arguments are required.
"""

import os

SENTENCE = (
    "Mint that day's dated Before Noon badge for every check-in "
    "before midday, so each morning has its own badge to win and "
    "the day's first check-in can never wait until night."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
