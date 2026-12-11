import os

LINE = "It works on my machine: localhost, warm cache, perfect .env, one user, and nobody watching. Production changed all five."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
