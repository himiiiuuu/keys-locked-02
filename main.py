"""Keys Locked 02 - one-sentence excuse from the keys themselves."""

import os

SENTENCE = (
    "You jingle me like loose change every morning, "
    "so I stayed inside to be missed at full volume."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one sentence.
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.endswith(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
