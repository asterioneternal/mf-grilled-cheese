"""Writes the entry's one-line recipe to /output/entry.txt."""
from pathlib import Path

LINE = 'Spread mayo on thick sourdough, dust the crust with grated parmesan, fill with grated sharp cheddar and gruyere, grill covered on medium-low 4 minutes a side until deep golden and crisp.'
OUT = Path('/output') / 'entry.txt'

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE, encoding='utf-8')

if __name__ == '__main__':
    main()
