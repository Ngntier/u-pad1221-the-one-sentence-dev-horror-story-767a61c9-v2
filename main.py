import os

SENTENCE = (
    "For 2,191 nights the backups reported success, so nobody checked "
    "them until the restore drill opened six years of perfectly "
    "compressed, timestamped, empty databases."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_dir + "/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
