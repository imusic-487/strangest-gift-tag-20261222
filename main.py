import os

TAG = (
    "To: The cat. From: The Christmas tree. It was you. "
    "The ornaments told me. This box is empty, like your remorse."
)


def main():
    candidates = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        candidates.append(os.path.join(out_dir, "entry.txt"))
    candidates.append(os.path.join("output", "entry.txt"))

    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(TAG)
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
