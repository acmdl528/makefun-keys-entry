# Your Keys Locked Themselves Inside — One-Sentence Excuse

Entry for the make.fun bounty "Your Keys Locked Themselves Inside - One-Sentence Excuse".

## What it does

Running `main.py` writes a single sentence — the keys' excuse for locking
themselves inside — to `/output/entry.txt` (UTF-8, 124 characters).

> You call it locking ourselves inside; we call it finally getting one quiet
> evening without being sat on in your back pocket.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no network access. The program asserts the entry is
1–200 characters and exactly one sentence before writing it.

## License

MIT — see `LICENSE`.
