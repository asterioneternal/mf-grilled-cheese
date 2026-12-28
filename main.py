"""Writes the entry's one-line recipe to /output/entry.txt."""
from pathlib import Path

LINE = "Spread mayo on thick-cut sourdough, dust it with grated parmesan (it crisps into a frico crust), fill with sharp cheddar and gruyere, grill covered on low 4-5 minutes a side until deep golden."
OUT = Path('/output') / 'entry.txt'

# Writes the entry file for the make.fun gate.
def main():
    """Write LINE to /output/entry.txt (creates the directory if needed)."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding='utf-8')

if __name__ == '__main__':
    main()
