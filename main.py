import os

ENTRY = "ERR_COFFEE_EMPTY: You pressed brew without water again, so the machine served you a cup of hot disappointment and billed it as premium."

def main():
    # Gate self-check: 1-180 chars, one sentence, at most 25 words.
    assert 1 <= len(ENTRY) <= 180, "entry length out of gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert len(ENTRY.split()) <= 25, "too many words"
    assert ENTRY.startswith("ERR_"), "must start with an error code"
    assert "\n" not in ENTRY and all(ord(c) >= 32 for c in ENTRY), "no newline/control chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written output differs from entry"

if __name__ == "__main__":
    main()
