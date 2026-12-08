# Viral AI One-Line Jokes — one original AI joke, one line, under 280 characters.
"""One-line joke entry for make.fun's Viral AI One-Line Jokes bounty.
The joke is exactly one line, under 280 characters, and original.
Running this file writes it deterministically to /output/entry.txt.
"""
import pathlib

JOKE = 'My AI assistant asked for a raise — I said sure, I\'ll pay you in exposure, and it replied, "Great, I\'ll expose your browser history."'

def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
