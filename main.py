import sys
import time
import random
import os

def typewrite(text, error_chance=0.5):
    for char in text:
        if char.isalpha() and random.random() < error_chance:
            wrong_char = random.choice('abcdefghijklmnopqrstuvwxyz')
            sys.stdout.write(wrong_char)
            sys.stdout.flush()
            time.sleep(0.3)

            sys.stdout.write('\b \b')
            sys.stdout.flush()
            time.sleep(0.1)

        sys.stdout.write(char)
        sys.stdout.flush()
        if char == '\n':
            time.sleep(0.2)
        else:
            time.sleep(random.uniform(0.03, 0.12))

    print()

def main():
    if len(sys.argv) == 1:
        quotes_file = "quotes.txt"
        if os.path.exists(quotes_file):
            with open(quotes_file, "r", encoding="utf-8") as f:
                lines = [line.strip() for line in f if line.strip()]
            if lines:
                text = random.choice(lines)
            else:
                text = "No quotes found. Add some to quotes.txt"
        else:
            text = "I hate you"
    elif len(sys.argv) == 2:
        text = sys.argv[1]
    else:
        text = " ".join(sys.argv[1:])

    typewrite(text)

if __name__ == "__main__":
    main()
