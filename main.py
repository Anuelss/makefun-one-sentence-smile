"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
Pure Python standard library; output is fixed and deterministic.
"""

from pathlib import Path

SENTENCE = (
    "You are not behind; you are just in the part of the story "
    "where the hero still thinks they're ordinary."
)


def check_gate(sentence: str) -> None:
    """Fail closed if the sentence would break the competition gate."""
    assert 1 <= len(sentence) <= 140, "sentence must be 1-140 characters"
    assert len(sentence) <= 280, "sentence must fit the 280-character gate"
    assert sentence.strip() == sentence, "no leading or trailing whitespace"
    assert "\n" not in sentence, "entry must be a single line"
    assert sentence.endswith("."), "entry must end as one sentence"
    assert sentence.count(".") == 1, "entry must be exactly one sentence"
    assert "http" not in sentence and "www." not in sentence, "no links"


def main() -> None:
    check_gate(SENTENCE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    assert written == SENTENCE, "read-back must match the sentence exactly"


if __name__ == "__main__":
    main()
