"""Validate the static Pages artifact. Run with --refresh-integrity after CSS/JS edits."""
import argparse
import base64
import hashlib
import re
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
POLICY = "default-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'; object-src 'none'; connect-src 'none'; worker-src 'none'; script-src 'self'; script-src-attr 'none'; style-src 'self'; style-src-attr 'none'; img-src 'self'; font-src 'self'; media-src 'self'; require-trusted-types-for 'script'; trusted-types 'none'"
PUBLIC = {
    ".nojekyll", "index.html", "style.css", "script.js",
    "assets/favicon.svg", "assets/hacu-logo.png", "assets/character.png",
    "assets/warehouse.png", "assets/hacu-trailer-poster.jpg", "assets/hacu-trailer.mp4",
    "assets/fonts/barlowcondensed-OFL.txt", "assets/fonts/dmsans-OFL.txt",
    "assets/fonts/dm-sans.woff2",
    *(f"assets/fonts/barlow-condensed-{w}.woff2" for w in (600, 700, 800, 900)),
}


def check_files():
    if SITE.is_symlink() or not SITE.is_dir():
        raise SystemExit("Expected a real site directory.")
    found = set()
    for entry in SITE.rglob("*"):
        name = entry.relative_to(SITE).as_posix()
        if entry.is_symlink():
            raise SystemExit(f"Symbolic link in publication directory: {name}")
        if name in ("assets", "assets/fonts") and entry.is_dir():
            continue
        if name not in PUBLIC or not entry.is_file() or entry.stat().st_nlink != 1:
            raise SystemExit(f"Unexpected public file, directory or link: {name}")
        found.add(name)
    if found != PUBLIC:
        raise SystemExit(f"Missing public files: {sorted(PUBLIC - found)}")


def asset_attributes(name):
    digest = hashlib.sha384((SITE / name).read_bytes()).digest()
    value = base64.b64encode(digest).decode("ascii")
    attr = "src" if name.endswith(".js") else "href"
    return f'{attr}="./{name}?v={digest.hex()[:12]}" integrity="sha384-{value}"'


def update_integrity(html):
    for name in ("style.css", "script.js"):
        pattern = r'(?:src|href)="\./' + re.escape(name) + r'(?:\?v=[a-f0-9]+)?"(?: integrity="[^"]*")?'
        html, n = re.subn(pattern, asset_attributes(name), html)
        if n != 1:
            raise SystemExit(f"Expected exactly one reference to {name}.")
    return html


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.csp = self.referrer = self.scripts = self.stylesheets = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if len(a) != len(attrs) or any(k.startswith("on") or k == "style" for k in a):
            raise SystemExit(f"Unexpected attributes on <{tag}>")
        if tag in {"base", "style", "iframe", "frame", "embed", "object", "form"}:
            raise SystemExit(f"Unexpected element: {tag}")
        if tag == "meta" and "http-equiv" in a:
            if a["http-equiv"].lower() != "content-security-policy" or a.get("content") != POLICY:
                raise SystemExit("Unexpected HTTP-equivalent metadata or changed resource policy.")
            self.csp += 1
        if tag == "meta" and a.get("name") == "referrer" and a.get("content") == "no-referrer":
            self.referrer += 1
        if tag == "script":
            self.scripts += 1
            if not a.get("src", "").startswith("./script.js?") or "integrity" not in a:
                raise SystemExit("Only the integrity-checked local script is expected.")
        if tag == "link" and a.get("rel") == "stylesheet":
            self.stylesheets += 1
            if not a.get("href", "").startswith("./style.css?") or "integrity" not in a:
                raise SystemExit("Expected the integrity-checked local stylesheet.")
        for key in ("src", "href", "poster"):
            if key not in a:
                continue
            if self.csp != 1 or self.referrer != 1:
                raise SystemExit("Policies must precede all resources.")
            value = a[key] or ""
            if tag == "a" and key == "href" and (value.startswith("#") or value.startswith("mailto:")):
                continue
            if not value.startswith("./") or value.split("?")[0][2:] not in PUBLIC:
                raise SystemExit(f"Unexpected resource for {tag}.{key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-integrity", action="store_true")
    args = parser.parse_args()
    check_files()
    path = SITE / "index.html"
    html = path.read_text(encoding="utf-8")
    updated = update_integrity(html)
    if html != updated and not args.refresh_integrity:
        raise SystemExit("Asset hashes changed. Review edits, then run tools/check_site.py --refresh-integrity.")
    page = Page()
    page.feed(updated)
    page.close()
    if (page.csp, page.referrer, page.scripts, page.stylesheets) != (1, 1, 1, 1):
        raise SystemExit("Expected one CSP, referrer policy, script and stylesheet.")
    if html != updated:
        path.write_text(updated, encoding="utf-8")
    print(f"Verified {len(PUBLIC)} public files, page policies and SHA-384 integrity.")


if __name__ == "__main__":
    main()
