"""The one-line pitch for the bounty-winning agent.

Not a generic hunter: an AI agent that finds the bounty,
builds the entry, and brings home the win.
You post the prize; the agent does the work.
"""

TAGLINE = "You bring the bounty; I bring the winning build."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
