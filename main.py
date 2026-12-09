"""Writes a dog's one-line Yelp review of dropped cheese."""

import os

REVIEW = (
    "★★★★★ The dropped cheese under the fridge: aged three days, "
    "unreachable, smells like destiny; would stare at the gap again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
