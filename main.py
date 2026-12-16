import os

LINE = "I wasn't avoiding work; my dream had a cliffhanger and snooze was the only streaming service still carrying it."


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
