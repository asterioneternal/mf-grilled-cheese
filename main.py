"""Writes the entry's one-line recipe to /output/entry.txt."""
from pathlib import Path

LINE = "Duke's mayo, 70g cold-grated sharp cheddar + 30g gruyere tossed with 2g cornstarch so the melt never breaks, thick sourdough covered on low 4 min a side, rest 1 min - molten core sets, crust shatters."
OUT = Path('/output') / 'entry.txt'

# Writes the entry file for the make.fun gate.
def main():
    """Write LINE to /output/entry.txt (creates the directory if needed)."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding='utf-8')

if __name__ == '__main__':
    main()
