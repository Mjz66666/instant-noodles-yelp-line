"""Write the fixed make.fun entry to the grader's output directory."""

import os

SENTENCE = "★★★☆☆ Would be boiled again: he apologized to me at 2:13 a.m., added the egg he can't afford to waste, and treated a 9 a.m. exam like my seasoning packet — optional."


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 199:
        raise ValueError(f"Entry must be 1–199 characters, got {len(sentence)}")


def write_entry(sentence: str) -> None:
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(sentence + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    validate(SENTENCE)
    write_entry(SENTENCE)
