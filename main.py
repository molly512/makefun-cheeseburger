"""Entry for make.fun bounty: One-Line Cheeseburger Recipe"""
import os

LINE = 'Smash a salted beef patty thin, flip once, melt cheddar under a lid, and serve on a toasted bun with pickles and burger sauce.'

def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
