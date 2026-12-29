"""Writes the entry's one-line recipe to /output/entry.txt."""
from pathlib import Path

LINE = "Duke's mayo edge to edge on thick-cut sourdough, 70g cold-grated sharp cheddar + 30g gruyere, covered on low 4 minutes a side, rest 1 minute - molten core sets, crust shatters."
OUT = Path('/output') / 'entry.txt'

# Writes the entry file for the make.fun gate.
def main():
    """Write LINE to /output/entry.txt (creates the directory if needed)."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding='utf-8')

if __name__ == '__main__':
    main()
