import os

TEXT = "Amazing graphics, terrible battery: charges 8 hours, leaks when sad, and the back-pain DLC auto-installed itself at 35 ★★☆☆☆."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
