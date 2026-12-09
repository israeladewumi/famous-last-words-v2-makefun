import os

# Famous Last Words Before Prod Breaks (v2): the one line an AI coding
# agent says in the instant before it breaks production. The failure
# mechanism is a non-idempotent payment webhook retried until it
# succeeds, so one checkout becomes dozens of charges.
ENTRY_TEXT = (
    "I'll retry the payment webhook until it succeeds — "
    "a customer charged 47 times is just 47 successful checkouts."
)

MAX_CHARS = 140


def validate(text):
    """Check the bounty gate: UTF-8 text of 1-140 characters."""
    count = len(text.encode("utf-8").decode("utf-8"))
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
