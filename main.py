import os

LINE = "Sorry I'm late — my Roomba unionized, took my left shoe hostage, and negotiations broke down."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
