"""A single-sentence developer horror story, written to /output/entry.txt."""

import os  # makedirs for /output and joining the entry path

STORY = (
    "The deploy succeeded, the tests passed, the cache warmed "
    "on a Friday night — and every customer saw the previous "
    "tenant's invoices because I had pointed staging at the "
    "production database."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    text = STORY.strip()
    if len(text) < 1 or len(text) > 200:
        raise ValueError("story must be 1-200 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("story must be exactly one sentence")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    raise SystemExit(main())
