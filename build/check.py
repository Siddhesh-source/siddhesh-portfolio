"""Fail if a page points at a local file that does not exist."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
missing = []
for page in (ROOT / "index.html", ROOT / "blog" / "index.html", ROOT / "styles.css"):
    text = page.read_text(encoding="utf-8")
    links = re.findall(r'(?:src|href|poster)="([^"]+)"', text)
    links += re.findall(r'url\(["\']?([^"\')]+)', text)
    for link in set(links):
        path = re.split(r"[?#]", link)[0]
        if path and not re.match(r"[a-z]+:", path) and not (page.parent / path).exists():
            missing.append(f"{page.relative_to(ROOT)}: {link}")
print("\n".join(missing) or "All linked files exist.")
sys.exit(bool(missing))
