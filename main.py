import os

# Final last words: petty, specific, three beats, ends on the concrete couch.
LINE = (
    "My fan isn't screaming—it's cheering: 1% left, 47 Chrome tabs open, "
    "and I hid your charger behind the couch in March."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
