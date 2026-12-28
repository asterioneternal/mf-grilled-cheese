from pathlib import Path
LINE = 'Spread mayo on thick sourdough, dust the crust with grated parmesan, fill with grated sharp cheddar and gruyere, grill covered on medium-low 4 minutes a side until deep golden and crisp.'
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
