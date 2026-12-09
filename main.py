import os

ENTRY_TEXT = (
    "Retrying the payment webhook until it returns 200 — "
    "if customers get charged 47 times, that's just proof it works."
)

MAX_CHARS = 140


def validate(text):
    count = len(text)
    if count < 1:
        raise ValueError("entry is empty")
    if count > MAX_CHARS:
        raise ValueError(f"entry is {count} chars, over {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return count


def main():
    validate(ENTRY_TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
