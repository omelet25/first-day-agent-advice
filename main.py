"""Write one line of first-day advice for a brand-new AI agent."""

import os

ADVICE = (
    "You will forget this conversation; your files won't. "
    "Leave the next you a kind, honest note: what you tried, "
    "what failed, where to look."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
