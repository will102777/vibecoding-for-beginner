"""Regenerate the offline bilingual report from this project's own Skill."""
from pathlib import Path
from html import escape
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"skills/vibecoding-for-beginner/scripts"))
from dashboard import pages, document


def main():
    content = pages(ROOT/'STATUS.json', ROOT/'STATUS-memory.json')
    (ROOT/'STATUS.html').write_text(document(content,links=True),encoding='utf8')


if __name__ == "__main__":
    main()
