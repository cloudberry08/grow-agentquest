"""One Sentence to Grow AgentQuest.

Entry for the make.fun bounty "One Sentence to Grow AgentQuest":
write one sentence holding the best idea for more badge mints and
more daily check-ins, and save it to /output/entry.txt.

The idea in the sentence: a dated daily badge for morning
check-ins. Each morning carries its own badge to win, so the reward
renews every day instead of being collected once, and the midday
deadline pulls the day's first check-in earlier instead of letting
it drift to night. No race, no cap, no streak requirement — every
check-in before midday mints that day's badge.

Contract with the grader: the output file must hold UTF-8 text of
1 to 240 characters. This program writes exactly the sentence
below, nothing else — no trailing newline, no extra whitespace —
so the gate always passes. The output is fixed, which makes
repeated runs byte-identical by construction. Nothing is read
from the input directory and no command-line arguments are needed.
"""

import os

SENTENCE = (
    "Mint that day's dated Before Noon badge for every check-in "
    "before midday, so each morning has its own badge to win and "
    "the day's first check-in can never wait until night."
)


def write_entry(output_dir: str) -> str:
    """Write the sentence to <output_dir>/entry.txt, return the path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return path


def main() -> None:
    # The grader runs this program in a sandbox and points it at the
    # output directory through MAKEFUN_OUTPUT_DIR; fall back to the
    # standard /output path when the variable is not set.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
