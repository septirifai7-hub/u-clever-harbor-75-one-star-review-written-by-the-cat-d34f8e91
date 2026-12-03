"""One-Star Review, Written by the Cat: a home-office grievance."""

TEXT = (
    "One star: his warm keyboard was my bed, meetings invade my naps, "
    "and rent is still only treats."
)

import os


def main() -> None:
    home = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(home, exist_ok=True)
    target = os.path.join(home, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(TEXT + "\n")


if __name__ == "__main__":
    main()
