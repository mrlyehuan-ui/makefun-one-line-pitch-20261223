import os

TAGLINE = "You bring the bounty; I bring the winning build."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")

if __name__ == "__main__":
    main()
