"""Write a short rescue plan for an oversalted pot of vegetable soup."""

import os

ENTRY = """1. Ladle out one-third of the soup into a jug; chill and freeze it as salty stock for later.
2. Stir 3 cups hot unsalted water (or unsalted stock) into the pot, plus 2 potatoes diced small and 1 cup frozen peas or corn.
3. Simmer 10-12 minutes, until the potato is tender; taste. Still sharp? Add 1 more cup hot water.
4. Off the heat, add 2 teaspoons lemon juice or vinegar, 1/2 teaspoon sugar only if harsh, and fresh herbs or black pepper. Never add salt.
5. Serve at once with plain rice or unsalted bread.
Why: dilution spreads the same salt through more unsalted food; potato alone cannot pull salt out.
"""


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(words) <= 120, len(words)
    assert "http" not in ENTRY.lower()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
