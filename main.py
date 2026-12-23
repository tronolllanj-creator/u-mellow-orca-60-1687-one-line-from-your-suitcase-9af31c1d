import os
import sys

TEXT = "You left me by the door seven days while wet socks stewed in my lining and now you wonder why I reek"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = TEXT + "\n"
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("validation failed")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(f"Wrote {len(content)} chars to {path}")

if __name__ == "__main__":
    main()
