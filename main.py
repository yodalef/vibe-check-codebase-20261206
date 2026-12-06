# Vibe Check: one line of at most 199 characters naming the vibe the entrant's codebase gives off, for the make.fun competition.
# The specific detail is the 2021 comment that serves as the only test: "works, do not ask why".
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "My codebase gives off the vibe of a garage where every tool is labelled 'DO NOT TOUCH' and the only test is a comment from 2021 that says 'works, do not ask why'."
LIMIT = 199


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
