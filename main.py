import os

SENTENCE = (
    "You call it locking ourselves inside; we call it finally getting "
    "one quiet evening without being sat on in your back pocket."
)

def main():
    assert 1 <= len(SENTENCE) <= 200, "entry must be 1-200 characters"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "exactly one sentence"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
