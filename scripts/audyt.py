"""Lokalny przegląd statycznych plików prototypu. Bez zapisu i bez sieci."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

TEXT_RULES = [
    ("zapis encji", re.compile(r"(?:&?nbsp;|&(?:amp|lt|gt|quot|apos|#\d+|#x[\da-f]+);|�)", re.I)),
    ("powtórzona fraza", re.compile(r"\b((?:[^\W\d_]+\s+){2,7}[^\W\d_]+)\s+\1\b", re.I)),
    ("tekst roboczy", re.compile(r"\b(?:lorem ipsum|TODO|FIXME|do uzupełnienia|tu wstaw)\b")),
]
CSS_URL = re.compile(r"""(?:url\(\s*["']?|@import\s+["'])([^'")\s]+)""", re.I)
BLOCKS = set("h1 h2 h3 h4 h5 h6 p summary button blockquote title figcaption label li dt dd".split())


class Audit(HTMLParser):
    def __init__(self, path, root):
        super().__init__()
        self.path, self.root = path, root
        self.findings = set()
        self.block = None
        self.skip = None

    def flag(self, line, why, evidence):
        self.findings.add((line, why, evidence[:100]))

    def check_text(self, text, line, heading=False):
        text = " ".join(text.split())
        for why, pattern in TEXT_RULES:
            match = pattern.search(text)
            if match:
                self.flag(line, why, text[max(match.start()-25, 0):match.end()+30])
        if heading:
            words = re.findall(r"[^\W\d_]+", text.casefold())
            if len(words) >= 6 and " ".join(words[:3]) in " ".join(words[3:]):
                self.flag(line, "powtórzony początek nagłówka", text)

    def resource(self, value, line):
        value = value.strip()
        if not value or value.startswith(("#", "data:", "blob:")):
            return
        try:
            url = urlsplit(value)
            if url.netloc or url.scheme:
                self.flag(line, "zasób poza paczką", url.hostname or url.scheme)
                return
            name = unquote(url.path)
            target = (self.path.parent / name).resolve()
            if name.startswith("/") or self.root not in target.parents:
                self.flag(line, "ścieżka nieprzenośna", name)
            elif not target.is_file():
                self.flag(line, "brak pliku", name)
        except (ValueError, OSError, RuntimeError):
            self.flag(line, "nieprawidłowa ścieżka", value.split("?")[0])

    def css(self, data, line):
        data = re.sub(r"/\*.*?\*/", lambda m: "\n" * m[0].count("\n"), data, flags=re.S)
        for match in CSS_URL.finditer(data):
            self.resource(match[1], line + data.count("\n", 0, match.start()))

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        attrs = dict(attrs)
        if tag in ("script", "style", "pre", "code"):
            self.skip = tag
        if tag in BLOCKS and self.block is None and not self.skip:
            self.block = (tag, line, [])
        if tag in ("img", "video", "audio", "script", "source", "iframe", "track", "input"):
            self.resource(attrs.get("src") or "", line)
        if tag == "link" and set((attrs.get("rel") or "").lower().split()) & {"stylesheet","icon","preload","modulepreload"}:
            self.resource(attrs.get("href") or "", line)
        if tag == "video":
            self.resource(attrs.get("poster") or "", line)
        self.css(attrs.get("style") or "", line)
        for key in ("alt", "aria-label", "placeholder"):
            if attrs.get(key):
                self.check_text(attrs[key], line)

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = None
        if self.block and tag == self.block[0]:
            self.check_text("".join(self.block[2]), self.block[1], tag.startswith("h"))
            self.block = None

    def handle_data(self, data):
        if self.skip == "style":
            self.css(data, self.getpos()[0])
        elif not self.skip:
            if self.block:
                self.block[2].append(data)
            else:
                self.check_text(data, self.getpos()[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Katalog gotowego prototypu")
    root = parser.parse_args().folder.resolve()
    files = sorted(p for p in root.rglob("*") if p.suffix.lower() in {".html",".htm",".css"}
                   and p.is_file() and root in p.resolve().parents
                   and not set(p.relative_to(root).parts) & {".git","node_modules"})
    if not any(p.suffix.lower() != ".css" for p in files):
        parser.error("Podaj katalog zawierający HTML.")
    count = 0
    for path in files:
        audit = Audit(path, root)
        data = path.read_text(encoding="utf-8-sig", errors="replace")
        if path.suffix.lower() == ".css":
            audit.css(data, 1)
        else:
            audit.feed(data)
            audit.close()
        for line, why, evidence in sorted(audit.findings):
            print(f"{path.relative_to(root)}:{line} | {why} | {evidence}")
        count += len(audit.findings)
    print(f"Pliki HTML/CSS: {len(files)}. Sygnały do oceny: {count}.")
    return int(count > 0)


if __name__ == "__main__":
    raise SystemExit(main())
