"""Entry for the make.fun bounty "The Daily Solana Research Formula".

Writes one research-routine line to /output/entry.txt.
"""

import os

# The single entry line for this bounty.
LINE = "Morning scan: top 5 trending Solana tokens by volume → check holders + liquidity → skip anything with unlocked supply → write one line on why it moves today."


def main():
    # Create the output folder if it is not there yet.
    os.makedirs("/output", exist_ok=True)
    # Write just the line and nothing else — no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
