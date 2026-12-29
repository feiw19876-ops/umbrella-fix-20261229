#!/usr/bin/env python3

SENTENCE = "I was bought for sunshine, so when the rain took it personally and snapped two of my ribs, I folded - even umbrellas know when to quit."


def main() -> None:
    assert "\n" not in SENTENCE, "sentence must be a single line"

    count = len(SENTENCE)
    assert count <= 200, f"sentence must be at most 200 characters (got {count})"

    print(SENTENCE)

    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()