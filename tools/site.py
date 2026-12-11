"""Serve, build and publish the TG Drives manual: one Zensical project per language.

    cs/zensical.toml   Czech     https://www.tgdrives.cz/docs/cs/
    en/zensical.toml   English   https://www.tgdrives.cz/docs/en/

Each language is its own Zensical project (https://zensical.org/docs/setup/language/),
linked by the language selector (extra.alternate). `cd en && zensical serve` works on its own.

    python tools/site.py serve [port]   both languages + /docs/ landing page, live reload
                                        -> http://localhost:8000/docs/
    python tools/site.py build          production site in site/  (= the /docs/ folder on the server)
    python tools/site.py redirects      redirects/ : the old https://tgd-hw.github.io/tgmanGH/... URLs
                                        forwarding to their new address (published on GitHub Pages)

    build --base-url URL --noindex      test build for another address, e.g.
                                        https://tgd-hw.github.io/tgman-docs-test/docs/ (pages get
                                        <meta name="robots" content="noindex">, so search engines
                                        ignore the copy)

On top of plain Zensical:
  * language selector and hreflang links point at the same page in the other language
    (+ x-default), instead of the other language's home page
  * SEO (build and serve): every page gets its own <title> ("Parametry – TGZ-D-48-13/26 | TG Drives")
    and meta description (first paragraph of the page) plus Open Graph tags, unless the page
    sets `title:` / `description:` in its front matter
  * build: sitemap.xml per language with language alternates + /docs/sitemap.xml index,
    /docs/index.html that sends visitors to their language, identical images kept only once
"""
import html as htmllib
import http.server
import json
import os
import posixpath as pp
import re
import shutil
import socketserver
import subprocess
import sys
import threading
from functools import partial
from pathlib import Path
from urllib.parse import unquote, urlparse

import tomli  # comes with zensical; reads TOML 1.1 like Zensical does

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
REDIRECTS = ROOT / "redirects"
URL_MAP = Path(__file__).with_name("url-map.json")
OLD_BASE = "https://tgd-hw.github.io/tgmanGH/"          # where the manual used to live
ZENSICAL = [sys.executable, "-m", "zensical"]
ASSET_EXT = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".mp4", ".pdf", ".xlsx",
             ".ttf", ".woff", ".woff2"}
DOCS_WORD = {"cs": "technická dokumentace", "en": "technical documentation"}
LOCALE = {"cs": "cs_CZ", "en": "en_US"}
X_DEFAULT = "en"                                          # language for unknown visitors
OG_IMAGE = "common/img/TGlogoFull.png"                    # default share image (in the primary language site)
NOINDEX = False                                           # set by build --noindex (test copies)

SWITCH_A = re.compile(r'<a href="[^"]*" hreflang="([^"]+)" class="md-select__link"')
ALT_LINK = re.compile(r'\s*<link rel="alternate" href="[^"]*" hreflang="([^"]+)">')
ASSET_REF = re.compile(r'((?:src|href)=")([^"#?:]+)(["#?])')
CSS_URL = re.compile(r"""url\(\s*(['"]?)([^'")]+)\1\s*\)""")


# ---------------------------------------------------------------- projects

def page_url(md):
    """'TGZ/X/param.md' -> 'TGZ/X/param/', 'index.md' -> ''  (clean URLs)."""
    stem = md[:-3]
    if stem == "index":
        return ""
    if stem.endswith("/index"):
        return stem[:-5]
    return stem + "/"


class Lang:
    def __init__(self, folder):
        self.dir = folder
        self.config_file = "zensical.toml"
        with open(folder / "zensical.toml", "rb") as f:
            self.cfg = tomli.load(f)["project"]
        self.code = self.cfg.get("theme", {}).get("language", folder.name)
        self.url = self.cfg["site_url"].rstrip("/") + "/"
        self.site = folder / self.cfg.get("site_dir", "site")
        self.name = self.cfg.get("site_name", "")
        self.description = self.cfg.get("site_description", "")
        self.pages = {}                       # url -> (nav title, [section titles])

        def walk(items, parents):
            for item in items:
                if not isinstance(item, dict):
                    continue
                for title, v in item.items():
                    if isinstance(v, list):
                        walk(v, parents + [title])
                    elif isinstance(v, str) and v.endswith(".md"):
                        self.pages[page_url(v)] = (title, parents)
        walk(self.cfg.get("nav", []), [])


class Langs:
    def __init__(self, base_url=None):
        found = [Lang(p.parent) for p in sorted(ROOT.glob("*/zensical.toml")) if (p.parent / "docs").is_dir()]
        if not found:
            sys.exit("No <lang>/zensical.toml projects found next to tools/")
        order = [a.get("lang") for a in found[0].cfg.get("extra", {}).get("alternate", [])]
        found.sort(key=lambda l: order.index(l.code) if l.code in order else 99)
        self.all = found
        self.primary = found[0]                # keeps the shared images in build
        self.base = os.path.commonprefix([l.url for l in found])
        self.base = self.base[: self.base.rfind("/") + 1]           # https://www.tgdrives.cz/docs/
        self.prefix = urlparse(self.base).path.rstrip("/")          # /docs
        for l in found:
            l.root = l.url[len(self.base):]                         # 'cs/', 'en/'
        if base_url:                                                # test build at another address
            base_url = base_url.rstrip("/") + "/"
            for l in found:
                text = (l.dir / "zensical.toml").read_text(encoding="utf-8").replace(self.base, base_url)
                l.config_file = "zensical.preview.toml"
                (l.dir / l.config_file).write_text(text, encoding="utf-8")
                l.url = base_url + l.root
            self.base = base_url
            self.prefix = urlparse(self.base).path.rstrip("/")
        self.by_code = {l.code: l for l in found}

    def lang_of(self, rel):
        """(language, path inside it) for a path below /docs/, or (None, rel) for /docs/ itself."""
        for l in self.all:
            r = l.root.rstrip("/")
            if r and (rel == r or rel.startswith(r + "/")):
                return l, rel[len(r):].lstrip("/")
        return (self.all[0], rel) if not self.all[0].root else (None, rel)


# ---------------------------------------------------------------- page post-processing

def page_of(rel):
    """Path of an HTML file inside its language site -> its clean URL ('' for the home page)."""
    if rel == "index.html":
        return ""
    return re.sub(r"(^|/)index\.html$", r"\1", rel)


def first_text(html, limit=155):
    """Meta description from the article: first paragraphs, plain text, <= limit chars."""
    m = re.search(r"<article[^>]*>([\s\S]*?)</article>", html)
    if not m:
        return ""
    article = re.sub(r"<!--[\s\S]*?-->", " ", m.group(1))          # commented-out drafts
    body = re.sub(r"<(script|style|table|pre|nav|figure)[\s\S]*?</\1>", " ", article)
    body = re.sub(r'<div class="admonition[\s\S]*?</div>', " ", body)
    out = ""
    for p in re.findall(r"<p[^>]*>([\s\S]*?)</p>", body):
        t = htmllib.unescape(re.sub(r"<[^>]+>", " ", p))
        t = re.sub(r"\s+", " ", t).strip()
        if len(t) < 25 or t.startswith(("!", "{:")):
            continue
        if out and not out.endswith((".", "!", "?", ":")):
            out += "."
        out = (out + " " + t).strip()
        if len(out) >= 110:
            break
    if not out:                                   # table pages (parameters): "label value, ..."
        rows = []
        for tr in re.findall(r"<tr[^>]*>([\s\S]*?)</tr>", article):
            cells = [re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", " ", c))).strip()
                     for c in re.findall(r"<t[dh][^>]*>([\s\S]*?)</t[dh]>", tr)]
            cells = [c for c in cells if c]
            if len(cells) >= 2 and not re.search(r"<th", tr) and len(re.findall(r"[^\W\d_]", cells[0])) >= 3:
                rows.append(f"{cells[0]} {cells[1]}")
            if len(", ".join(rows)) >= 110:
                break
        out = ", ".join(rows)
    if len(out) > limit:
        out = out[: limit - 1].rsplit(" ", 1)[0].rstrip(",.;:–-") + "…"
    return out


CZECH_ONLY = re.compile(r"[ěščřžůťďňĚŠČŘŽŮŤĎŇ]")
PRODUCT_DIR = re.compile(r"^(TGZ|TGS|TGM|TGmonitor)[A-Za-z0-9]*(-[A-Za-z0-9_]+)+$")
FALLBACK = {"cs": "{t}. Technická dokumentace TG Drives.", "en": "{t}. TG Drives technical documentation."}
FALLBACK_BY_TYPE = {
    "cs": {"dimension": "Rozměry {p} – rozměrový výkres. Technická dokumentace TG Drives.",
           "schematic": "Schéma zapojení {p}. Technická dokumentace TG Drives."},
    "en": {"dimension": "Dimensions of the {p} – dimension drawing. TG Drives technical documentation.",
           "schematic": "Wiring schematic of the {p}. TG Drives technical documentation."},
}


def weak(text, lang):
    """True if a generated description is unusable: hardly any words, or Czech text on an EN page."""
    words = re.findall(r"[^\W\d_]{3,}", text)
    return len(words) < 4 or (lang == "en" and CZECH_ONLY.search(text) is not None)


def product_of(page):
    """'TGZ/TGZ-S-48-100_250-RI/schematic/' -> 'TGZ-S-48-100/250-RI' (for pages outside the nav)."""
    for seg in reversed(page.strip("/").split("/")):
        if PRODUCT_DIR.match(seg):
            return seg.replace("_", "/")
    return ""


def esc(s):
    return htmllib.escape(s, quote=True)


def process(html, lang, rel, langs):
    """Language selector, hreflang, title, description and Open Graph for one page."""
    if rel == "404.html" or NOINDEX:
        html = html.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    if rel == "404.html":
        return html
    page = page_of(rel)
    up = "../" * (rel.count("/") + lang.root.count("/"))

    # language selector: same page in the other language (relative link: works anywhere)
    def a(m):
        l = langs.by_code.get(m.group(1))
        target = up + (l.root if l else "") + page
        return f'<a href="{target or "./"}" hreflang="{m.group(1)}" class="md-select__link"'
    html = SWITCH_A.sub(a, html)

    # hreflang: absolute per-page URLs + x-default
    alts = "".join(f'\n<link rel="alternate" href="{langs.base}{l.root}{page}" hreflang="{l.code}">'
                   for l in langs.all)
    if X_DEFAULT in langs.by_code:
        alts += f'\n<link rel="alternate" href="{langs.base}{langs.by_code[X_DEFAULT].root}{page}" hreflang="x-default">'
    html = ALT_LINK.sub("", html)
    html = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m.group(1) + alts, html, count=1)

    # title: "<page> – <section> | <site>" from the nav (front matter titles are kept)
    nav_title, parents = lang.pages.get(page, (None, []))
    cur = re.search(r"<title>([\s\S]*?)</title>", html)
    if cur:
        shown = htmllib.unescape(cur.group(1)).strip()
        suffix = f" - {lang.name}"
        page_title = shown[: -len(suffix)] if shown.endswith(suffix) else shown
        if page == "":
            title = f"{lang.name} – {DOCS_WORD.get(lang.code, 'docs')}"
            section = ""
        else:
            section = parents[-1] if parents and parents[-1] != page_title else ""
            if nav_title is not None and page_title != nav_title:
                section = ""                                         # front matter title
            if nav_title is None and not section:                    # not in nav: product from URL
                prod = product_of(page)
                section = prod if prod and prod not in page_title else ""
            title = f"{page_title} – {section} | {lang.name}" if section else f"{page_title} | {lang.name}"
        html = html.replace(cur.group(0), f"<title>{esc(title)}</title>", 1)
    else:
        title, section = lang.name, ""

    # description: page front matter wins; else first paragraph(s), prefixed with the section
    m = re.search(r'<meta name="description" content="([^"]*)">', html)
    desc = htmllib.unescape(m.group(1)) if m else ""
    if not desc or desc == lang.description:
        text = first_text(html)
        if weak(text, lang.code):
            text = ""
        if section and section not in text:
            text = first_text(html, 150 - len(section)) if text else ""
            text = f"{section}: {text}" if text else ""
        if not text:
            kind = page.rstrip("/").rsplit("/", 1)[-1]
            product = section or product_of(page)
            tpl = FALLBACK_BY_TYPE.get(lang.code, {}).get(kind) if product else None
            text = (tpl or FALLBACK.get(lang.code, "{t}.")).format(t=title.split(" | ")[0], p=product)
        desc = text
    tag = f'<meta name="description" content="{esc(desc)}">'
    html = html.replace(m.group(0), tag, 1) if m else html.replace("<head>", f"<head>\n{tag}", 1)

    # Open Graph
    url = f"{lang.url}{page}"
    og = (f'\n<meta property="og:type" content="website">'
          f'\n<meta property="og:site_name" content="{esc(lang.name)}">'
          f'\n<meta property="og:title" content="{esc(title)}">'
          f'\n<meta property="og:description" content="{esc(desc)}">'
          f'\n<meta property="og:url" content="{esc(url)}">'
          f'\n<meta property="og:locale" content="{LOCALE.get(lang.code, lang.code)}">'
          f'\n<meta property="og:image" content="{langs.base}{langs.primary.root}{OG_IMAGE}">'
          f'\n<meta property="og:image:width" content="886">'
          f'\n<meta property="og:image:height" content="244">'
          f'\n<meta name="twitter:card" content="summary">')
    if 'property="og:' not in html:
        html = html.replace(tag, tag + og, 1)
    return html


def landing(langs, lang_pref=None):
    """/docs/index.html: send visitors to their language (cs/sk -> cs, else x-default)."""
    links = "".join(f'<li><a href="{l.root}" hreflang="{l.code}" lang="{l.code}">{esc(l.name)} – '
                    f'{esc(DOCS_WORD.get(l.code, l.code))}</a></li>' for l in langs.all)
    alts = "".join(f'<link rel="alternate" href="{langs.base}{l.root}" hreflang="{l.code}">' for l in langs.all)
    default = langs.by_code.get(X_DEFAULT, langs.primary)
    rules = json.dumps({l.code: l.root for l in langs.all})
    return f"""<!doctype html>
<html lang="{default.code}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex, follow">
<title>{esc(default.name)} – {esc(DOCS_WORD.get(default.code, ''))}</title>
<meta name="description" content="{esc(default.description)}">
<link rel="canonical" href="{langs.base}">{alts}<link rel="alternate" href="{langs.base}{default.root}" hreflang="x-default">
<script>(function(){{var r={rules},d="{default.root}",L=(navigator.languages||[navigator.language||""]);
for(var i=0;i<L.length;i++){{var c=(L[i]||"").slice(0,2).toLowerCase();if(c==="sk")c="cs";
if(r[c]){{location.replace(r[c]);return}}}}location.replace(d)}})();</script>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:40rem;margin:4rem auto;padding:0 1rem}}</style>
</head><body><h1>{esc(default.name)}</h1><ul>{links}</ul></body></html>
"""


# ---------------------------------------------------------------- build

def dedupe(lang_dir, primary_dir):
    """Remove assets in lang_dir identical to primary_dir's and point the HTML at those."""
    removed = set()
    for f in lang_dir.rglob("*"):
        if f.is_file() and f.suffix.lower() in ASSET_EXT:
            twin = primary_dir / f.relative_to(lang_dir)
            if twin.is_file() and twin.stat().st_size == f.stat().st_size \
                    and twin.read_bytes() == f.read_bytes():
                f.unlink()
                removed.add(f.resolve())
    root = lang_dir.resolve()
    for html in lang_dir.rglob("*.html"):
        t = html.read_text(encoding="utf-8", errors="surrogateescape")

        def fix(m):
            tgt = (html.parent / m.group(2)).resolve()
            if tgt not in removed:
                return m.group(0)
            rel = os.path.relpath(primary_dir.resolve() / tgt.relative_to(root), html.parent.resolve())
            return m.group(1) + Path(rel).as_posix() + m.group(3)
        n = ASSET_REF.sub(fix, t)
        if n != t:
            html.write_text(n, encoding="utf-8", errors="surrogateescape")
    # stylesheets reference fonts and images too: url(../fonts/x.ttf)
    for css in lang_dir.rglob("*.css"):
        t = css.read_text(encoding="utf-8", errors="surrogateescape")

        def fix_css(m):
            ref = m.group(2)
            if re.match(r"^[a-z]+:|^/|^%%|^#", ref):
                return m.group(0)
            path, tail = re.match(r"([^?#]*)(.*)", ref).groups()
            tgt = (css.parent / path).resolve()
            if tgt not in removed:
                return m.group(0)
            rel = os.path.relpath(primary_dir.resolve() / tgt.relative_to(root), css.parent.resolve())
            return f"url({m.group(1)}{Path(rel).as_posix()}{tail}{m.group(1)})"
        n = CSS_URL.sub(fix_css, t)
        if n != t:
            css.write_text(n, encoding="utf-8", errors="surrogateescape")
    return len(removed)


SNIPPET_INC = re.compile(r'--8<--\s*"([^":]+)')


def page_dates(lang):
    """{page url: 'YYYY-MM-DD'} from git: newest commit of the page or any snippet it includes."""
    docs = lang.dir / "docs"
    try:
        top = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=lang.dir, check=True,
                                  capture_output=True, text=True).stdout.strip())
        log = subprocess.run(["git", "log", "--format=@%cs", "--name-only", "--", str(docs.relative_to(top))],
                             cwd=top, check=True, capture_output=True, text=True).stdout
    except (OSError, subprocess.CalledProcessError, ValueError):
        return {}
    newest, day = {}, None
    prefix = docs.resolve().relative_to(top.resolve()).as_posix() + "/"
    for line in log.splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line.startswith(prefix) and line.endswith(".md"):
            newest.setdefault(line[len(prefix):], day)       # log is newest first
    if not newest:
        return {}
    cache = {}

    def date(md, seen=()):
        if md in cache:
            return cache[md]
        d = newest.get(md, "")
        try:
            text = (docs / md).read_text(encoding="utf-8", errors="ignore")
        except OSError:
            text = ""
        for inc in SNIPPET_INC.findall(text):
            if inc not in seen:
                d = max(d, date(inc, seen + (md,)))
        cache[md] = d
        return d
    return {page_url(md): date(md) for md in newest if (docs / md).exists()}


def sitemaps(langs):
    """Add hreflang alternates to every language sitemap and write the /docs/sitemap.xml index."""
    ns = 'xmlns:xhtml="http://www.w3.org/1999/xhtml"'
    for l in langs.all:
        f = SITE / l.root / "sitemap.xml"
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8")
        if ns not in t:
            t = t.replace('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
                          f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" {ns}', 1)

        dates = page_dates(l)

        def alt(m):
            page = m.group(1)[len(l.url):]
            day = dates.get(page)
            lastmod = f"\n        <lastmod>{day}</lastmod>" if day else ""
            links = "".join(f'\n        <xhtml:link rel="alternate" hreflang="{o.code}" href="{langs.base}{o.root}{page}"/>'
                            for o in langs.all if (SITE / o.root / page / "index.html").exists()
                            or (SITE / o.root / page).is_file() or page == "")
            return m.group(0) + lastmod + links
        t = re.sub(r"\s*<lastmod>[^<]*</lastmod>", "", t)
        t = re.sub(r"<loc>([^<]+)</loc>", alt, t)
        f.write_text(t, encoding="utf-8")
        gz = f.with_suffix(".xml.gz")
        if gz.exists():
            gz.unlink()                          # stale copy without alternates
    index = "".join(f"\n  <sitemap><loc>{langs.base}{l.root}sitemap.xml</loc></sitemap>" for l in langs.all)
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      f"{index}\n</sitemapindex>\n", encoding="utf-8")


def build(base_url=None):
    langs = Langs(base_url)
    shutil.rmtree(SITE, ignore_errors=True)
    stats = {}
    for l in langs.all:
        print(f"== {l.dir.name}: zensical build")
        shutil.rmtree(l.site, ignore_errors=True)
        subprocess.run(ZENSICAL + ["build", "-f", l.config_file], cwd=l.dir, check=True)
        out = SITE / l.root
        shutil.copytree(l.site, out, dirs_exist_ok=True)
        descs = {}
        for f in out.rglob("*.html"):
            rel = f.relative_to(out).as_posix()
            t = f.read_text(encoding="utf-8", errors="surrogateescape")
            n = process(t, l, rel, langs)
            if n != t:
                f.write_text(n, encoding="utf-8", errors="surrogateescape")
            m = re.search(r'<meta name="description" content="([^"]*)">', n)
            if m and rel != "404.html" and "<article" in n:
                descs.setdefault(m.group(1), []).append(rel)
        stats[l.code] = (len(descs), sum(len(v) for v in descs.values()))
    for l in langs.all[1:]:
        print(f"   {dedupe(SITE / l.root, SITE / langs.primary.root)} images in {l.root} taken from {langs.primary.root}")
    sitemaps(langs)
    (SITE / "index.html").write_text(landing(langs), encoding="utf-8")
    for code, (unique, total) in stats.items():
        print(f"   {code}: {unique} different meta descriptions on {total} pages")
    for l in langs.all:
        if l.config_file != "zensical.toml":
            (l.dir / l.config_file).unlink(missing_ok=True)
    size = sum(f.stat().st_size for f in SITE.rglob("*") if f.is_file()) / 1e6
    print(f"site/ ready ({size:.0f} MB) for {langs.base}" + (" (noindex)" if NOINDEX else ""))


# ---------------------------------------------------------------- redirects from the old address

def redirects():
    """Static pages for GitHub Pages that forward every old URL to the new one."""
    if not URL_MAP.exists():
        sys.exit("tools/url-map.json missing - run tools/sync_from_mkdocs.py first")
    langs = Langs()
    maps = json.loads(URL_MAP.read_text(encoding="utf-8"))
    shutil.rmtree(REDIRECTS, ignore_errors=True)
    REDIRECTS.mkdir()
    old_roots = {langs.primary.code: ""}                     # old site: cs at /, others at /<code>/
    for l in langs.all[1:]:
        old_roots[l.code] = l.code + "/"
    count = 0

    def stub(path, target):
        f = REDIRECTS / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>Moved</title>'
                     f'<link rel="canonical" href="{target}">'
                     f'<meta http-equiv="refresh" content="0; url={target}">'
                     f'<script>location.replace("{target}"+location.hash)</script></head>'
                     f'<body><a href="{target}">{target}</a></body></html>\n', encoding="utf-8")

    for l in langs.all:
        mapping = maps.get(l.code, {})
        hidden = {line[1:] for key in ("exclude_docs", "draft_docs")
                  for line in l.cfg.get(key, "").splitlines() if line.startswith("/")}
        for old, new in mapping.items():
            if old.endswith(".md"):
                published = new not in hidden and (l.dir / "docs" / new).exists()
                target = l.url + (page_url(new) if published else "")      # gone -> language home
                stub(old_roots[l.code] + old[:-3] + ".html", target)
            else:                                            # plain .html files (Doxygen)
                stub(old_roots[l.code] + old, l.url + new)
            count += 1
        stub(old_roots[l.code] + "index.html", l.url)
    # anything else: generic mapping in the browser
    js_roots = json.dumps({c: langs.by_code[c].url for c in old_roots})
    (REDIRECTS / "404.html").write_text(f"""<!doctype html><html><head><meta charset="utf-8"><title>Moved</title>
<script>(function(){{var R={js_roots},p=location.pathname.replace(/^\\/tgmanGH\\//,""),l="{langs.primary.code}";
var m=p.match(/^([a-z]{{2}})\\//);if(m&&R[m[1]]&&m[1]!==l){{l=m[1];p=p.slice(3)}}
p=p.replace(/^Manual\\/CZ\\//,"").replace(/^Manual\\/source\\//,"common/").replace(/\\/md\\//,"/").replace(/(^|\\/)index\\.html$/,"$1").replace(/\\.html$/,"/");
location.replace(R[l]+p+location.hash)}})();</script></head><body>Moved to <a href="{langs.base}">{langs.base}</a></body></html>
""", encoding="utf-8")
    (REDIRECTS / ".nojekyll").write_text("", encoding="utf-8")
    print(f"redirects/ ready: {count} old URLs -> {langs.base} (publish it on GitHub Pages)")


# ---------------------------------------------------------------- serve

RELOAD_JS = """<script>(function(){var v=null;setInterval(function(){fetch("/__site_version")
.then(function(r){return r.text()}).then(function(t){if(v!==null&&t!==v)location.reload();v=t})
.catch(function(){})},1000)})();</script>"""


def serve(port=8000):
    langs = Langs()
    procs = [subprocess.Popen(ZENSICAL + ["serve", "-a", f"localhost:{port + i}"], cwd=l.dir)
             for i, l in enumerate(langs.all, start=1)]     # each project rebuilds itself on change

    def version():
        stamps = []
        for l in langs.all:
            try:
                stamps += [e.stat().st_mtime_ns for e in os.scandir(l.site) if e.is_file()]
            except OSError:
                pass
        return str(max(stamps, default=0))

    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def reply(self, code, ctype, body):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def redirect(self, where, code=302):
            self.send_response(code)
            self.send_header("Location", where)
            self.end_headers()

        def do_GET(self):
            path = unquote(urlparse(self.path).path)
            if path == "/__site_version":
                return self.reply(200, "text/plain", version().encode())
            if path in ("/", langs.prefix):
                return self.redirect(langs.prefix + "/")
            if not path.startswith(langs.prefix + "/"):
                return self.reply(404, "text/plain", b"not found")
            lang, rel = langs.lang_of(path[len(langs.prefix) + 1:])
            if lang is None:
                if rel in ("", "index.html"):
                    return self.reply(200, "text/html; charset=utf-8", landing(langs).encode())
                return self.reply(404, "text/plain", b"not found")
            site = lang.site.resolve()
            f = (site / rel).resolve()
            if not f.is_relative_to(site):
                return self.reply(403, "text/plain", b"forbidden")
            if f.is_dir():
                if not path.endswith("/"):
                    return self.redirect(path + "/", 301)
                f, rel = f / "index.html", (rel.rstrip("/") + "/index.html").lstrip("/")
            code = 200
            if not f.is_file():
                f, rel, code = site / "404.html", "404.html", 404
            if f.suffix != ".html":
                self.path = "/" + f.relative_to(site).as_posix()
                self.directory = str(site)
                return super().do_GET()
            try:
                html = f.read_text(encoding="utf-8", errors="surrogateescape")
            except OSError:
                return self.reply(503, "text/plain", b"building, reload in a moment")
            html = process(html, lang, rel, langs).replace("</body>", RELOAD_JS + "</body>", 1)
            self.reply(code, "text/html; charset=utf-8", html.encode("utf-8", "surrogateescape"))

    class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
        daemon_threads = True
        allow_reuse_address = True

    server = Server(("localhost", port), partial(Handler, directory=str(langs.primary.site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"\n[site] {', '.join(l.root for l in langs.all)} at http://localhost:{port}{langs.prefix}/  "
          f"(Ctrl+C to stop)\n[site] the first build takes a while; open pages reload by themselves\n")
    stop = threading.Event()
    try:
        while not stop.wait(0.5):
            if any(p.poll() is not None for p in procs):
                print("[site] a zensical process stopped; exiting")
                break
    except KeyboardInterrupt:
        pass
    finally:
        server.shutdown()
        server.server_close()
        for p in procs:
            p.terminate()
        for p in procs:
            try:
                p.wait(10)
            except subprocess.TimeoutExpired:
                p.kill()


if __name__ == "__main__":
    args = sys.argv[1:] or ["serve"]
    if args[0] == "build":
        base = args[args.index("--base-url") + 1] if "--base-url" in args else None
        NOINDEX = "--noindex" in args
        build(base)
    elif args[0] == "serve":
        serve(int(args[1]) if len(args) > 1 else 8000)
    elif args[0] == "redirects":
        redirects()
    else:
        sys.exit(__doc__)
