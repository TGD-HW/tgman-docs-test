"""Refresh the Zensical projects (cs/, en/, tables/) from the MkDocs repository.

The MkDocs repo (suffix layout: docs/page.md + docs/page.en.md, i18n plugin in mkdocs.yml)
stays the place where the manual is edited until the switch. This script copies its current
state into the one-project-per-language layout used here:

    <mkdocs>/docs/page.md           -> cs/docs/page.md
    <mkdocs>/docs/page.en.md        -> en/docs/page.md        (.en. references rewritten)
    <mkdocs>/docs/img.en.webp       -> en/docs/img.webp
    shared images, untranslated     -> copied into en/docs as well
    <mkdocs>/docs/Manual/source/tab -> tables/                (generator writes into cs/ and en/)
    <mkdocs>/overrides              -> overrides/
    nav + nav_translations          -> nav in cs/zensical.toml and en/zensical.toml

Everything else in cs/zensical.toml and en/zensical.toml (theme, plugins, extensions) is
kept; Markdown extensions that are new in mkdocs.yml are added. The site/display fixes from
tools/fixes.json are applied again (skipped where upstream has already fixed them).

    python tools/sync_from_mkdocs.py C:\\Users\\Public\\Documents\\tgmanGH --dry-run
    python tools/sync_from_mkdocs.py C:\\Users\\Public\\Documents\\tgmanGH

Stop `tools/site.py serve` first (Windows locks open files). cs/docs, en/docs and tables/
are replaced completely: edit the MkDocs repo, not these folders, until you switch over.
"""
import json
import re
import shutil
import sys
from pathlib import Path

import tomli
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import layout  # noqa: E402  clean URL layout

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".sync"
FIXES = Path(__file__).with_name("fixes.json")
URL_MAP = Path(__file__).with_name("url-map.json")   # old -> new paths, for redirects
NOT_PUBLISHED = ["*.py", "*.b64"]                     # helper scripts that live in docs/
KEEP = ["javascripts/i18n-switch.js"]        # files of ours that the MkDocs repo does not have
ASSET = r"md|webp|png|svg|jpe?g|gif|xlsx|pdf"
SNIPPET = re.compile(r'--8<--\s*"([^"]+)"')
MD_LINK = re.compile(r"\]\(([^)#\s]+\.md)")
DRY = "--dry-run" in sys.argv


def say(*a):
    print(("[dry-run] " if DRY else "") + " ".join(str(x) for x in a))


# ------------------------------------------------------------------ mkdocs.yml

class Loader(yaml.SafeLoader):
    pass


Loader.add_constructor("!ENV", lambda l, n: None)
Loader.add_multi_constructor("tag:yaml.org,2002:python/name:",
                             lambda l, s, n: s.replace("material.extensions", "zensical.extensions"))


def read_mkdocs(src):
    cfg = yaml.load((src / "mkdocs.yml").read_text(encoding="utf-8"), Loader=Loader)
    i18n = next((p["i18n"] for p in cfg.get("plugins", []) if isinstance(p, dict) and "i18n" in p), None)
    if not i18n:
        sys.exit("mkdocs.yml has no i18n plugin configuration")
    langs = [l for l in i18n["languages"] if l.get("build", True)]
    default = next(l["locale"] for l in langs if l.get("default"))
    exts = {}
    for e in cfg.get("markdown_extensions", []):
        name, conf = (e, {}) if isinstance(e, str) else next(iter(e.items()))
        exts[name.replace("material.extensions", "zensical.extensions")] = conf or {}
    snip = exts.get("pymdownx.snippets", {})
    bases = [b[len("docs/"):] if b.startswith("docs/") else b for b in snip.get("base_path", ["docs"])]
    return cfg, langs, default, exts, bases


# ------------------------------------------------------------------ TOML text helpers

def key(k):
    return k if re.fullmatch(r"[A-Za-z0-9_-]+", k) else json.dumps(k, ensure_ascii=False)


def val(v, ind=0):
    pad = "  " * ind
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        if not v:
            return "[]"
        if all(isinstance(x, (str, int, float, bool)) for x in v) and len(", ".join(map(str, v))) < 70:
            return "[" + ", ".join(val(x) for x in v) + "]"
        return "[\n" + "".join(f"{pad}  {val(x, ind + 1)},\n" for x in v) + f"{pad}]"
    if isinstance(v, dict):
        if not v:
            return "{}"
        items = [f"{key(k)} = {val(x, ind + 1)}" for k, x in v.items()]
        one = "{ " + ", ".join(items) + " }"
        if "\n" not in one and len(one) < 90:
            return one
        return "{\n" + "".join(f"{pad}  {i},\n" for i in items) + f"{pad}}}"
    raise TypeError(type(v))


def translate_nav(nav, tr):
    out = []
    for item in nav:
        if isinstance(item, dict):
            out.append({tr.get(k, k): translate_nav(v, tr) if isinstance(v, list) else v
                        for k, v in item.items()})
        else:
            out.append(item)
    return out


def replace_block(text, start_pat, new, what):
    m = re.search(start_pat, text, re.M)
    if not m:
        sys.exit(f"could not find {what} in zensical.toml")
    if new.startswith("nav"):
        end = text.index("\n]\n", m.start()) + 3
    else:
        end = text.index('"""\n', text.index('"""', m.start()) + 3) + 4
    return text[:m.start()] + new + text[end:]


def update_toml(path, nav, fragments, drafts, description, exts):
    t = path.read_text(encoding="utf-8")
    old = tomli.loads(t)["project"]
    t = replace_block(t, r"^nav = \[", "nav = " + val(nav) + "\n", "nav")
    excl = "\n".join(["# helper scripts kept next to the sources"] + NOT_PUBLISHED
                     + ["# snippet fragments: only used through --8<--, not pages of their own"]
                     + [f"/{f}" for f in fragments])
    draft = "\n".join(["# pages that are neither in nav nor linked: built by `zensical serve` only"]
                      + [f"/{d}" for d in drafts])
    t = replace_block(t, r'^exclude_docs = """', f'exclude_docs = """\n{excl}\n"""\n', "exclude_docs")
    t = replace_block(t, r'^draft_docs = """', f'draft_docs = """\n{draft}\n"""\n', "draft_docs")
    if description:
        line = "site_description = " + json.dumps(description, ensure_ascii=False)
        if re.search(r"^site_description = .*$", t, re.M):
            t = re.sub(r"^site_description = .*$", lambda m: line, t, count=1, flags=re.M)
    # Markdown extensions added in mkdocs.yml
    have = set(old.get("markdown_extensions", {}))
    have |= {f"pymdownx.{k}" for k in old.get("markdown_extensions", {}).get("pymdownx", {})}
    added = []
    for name, conf in exts.items():
        if name not in have and name != "pymdownx":
            k = "pymdownx." + key(name.split(".", 1)[1]) if name.startswith("pymdownx.") else key(name)
            t = re.sub(r"^\[project\.markdown_extensions\]\n",
                       lambda m: m.group(0) + f"{k} = {val(conf)}\n", t, count=1, flags=re.M)
            added.append(name)
    # logo, favicon, ... : old Manual/ paths -> clean layout
    t = re.sub(r'"(Manual/[^"]+)"', lambda m: json.dumps(layout.new_path(m.group(1)), ensure_ascii=False), t)
    # snippets are referenced docs-relative after the clean layout
    t = re.sub(r"^(\s*)base_path = \[[^\]]*\]", r'\1base_path = ["docs"]', t, count=1, flags=re.M)
    tomli.loads(t)                                   # must stay valid
    return t, added


# ------------------------------------------------------------------ content

def page_sets(docs, nav, bases):
    navset = set()

    def walk(items):
        for item in items:
            for v in (item.values() if isinstance(item, dict) else [item]):
                walk(v) if isinstance(v, list) else navset.add(v)
    walk(nav)
    docs_r = docs.resolve()
    linked, snippets = set(), set()
    for p in docs.rglob("*.md"):
        text = p.read_text(encoding="utf-8", errors="ignore")
        for m in MD_LINK.finditer(text):
            t = (p.parent / m.group(1)).resolve()
            if t.is_relative_to(docs_r):
                linked.add(t.relative_to(docs_r).as_posix())
        for m in SNIPPET.finditer(text):
            for b in bases:
                t = (b / m.group(1).split(":")[0]).resolve()
                if t.is_file() and t.is_relative_to(docs_r):
                    snippets.add(t.relative_to(docs_r).as_posix())
                    break
    fragments, drafts = [], []
    for p in docs.rglob("*.md"):
        rel = p.relative_to(docs).as_posix()
        if rel in navset or rel in linked:
            continue
        (fragments if rel in snippets else drafts).append(rel)
    return sorted(fragments), sorted(drafts)


def apply_fixes(project_dirs):
    if not FIXES.exists():
        return []
    out = []
    for fx in json.loads(FIXES.read_text(encoding="utf-8")):
        if fx.get("type") == "copy":
            for d in project_dirs:
                dst, src = d / "docs" / fx["to"], d / "docs" / fx["from"]
                if not dst.exists() and src.exists():
                    shutil.copyfile(src, dst)
                    out.append(f"{d.name}: {fx['to']} (copied from {fx['from']})")
            continue
        p = project_dirs[0 if fx["lang"] == "cs" else 1] / "docs" / fx["file"]
        if not p.exists():
            continue
        data = p.read_bytes().decode("utf-8")
        if fx["old"] in data:
            p.write_bytes(data.replace(fx["old"], fx["new"]).encode("utf-8"))
            out.append(f"{fx['lang']}: {fx['file']}")
    return out


GENERATOR_PATCH = '''
# --- added by tools/sync_from_mkdocs.py: write into the language projects ------------------
# The paths below were written for docs/Manual/source/tab. Czech tables now go to cs/docs,
# English (*.en.xlsx -> *.en.md) to en/docs without the .en suffix.
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _clean(rel):
    # same as tools/layout.py new_path: Manual/CZ/X/md/p.md -> X/p.md, Manual/source/... -> common/...
    p = rel.split("/")
    if p[:2] == ["Manual", "CZ"]:
        p = p[2:]
    elif p[:2] == ["Manual", "source"]:
        p = ["common"] + p[2:]
    return "/".join(x for i, x in enumerate(p) if not (x == "md" and i < len(p) - 1))


def _route(output_file):
    rel = os.path.normpath(os.path.join("Manual", "source", "tab", output_file)).replace("\\\\", "/")
    if rel.endswith(".en.md"):
        return os.path.join(_ROOT, "en", "docs", _clean(rel[:-6] + ".md"))
    return os.path.join(_ROOT, "cs", "docs", _clean(rel))
# ----------------------------------------------------------------------------------------
'''


def patch_generator(path):
    t = path.read_text(encoding="utf-8")
    if "_route(" in t or "def save_markdown_table" not in t:
        return
    if "\nimport os\n" in "\n" + t:
        t = t.replace("import os\n", "import os\n" + GENERATOR_PATCH, 1)
    else:
        first = t.index("\n") + 1
        t = t[:first] + "import os\n" + GENERATOR_PATCH + t[first:]
    t = t.replace("def save_markdown_table(markdown_table, output_file):\n",
                  "def save_markdown_table(markdown_table, output_file):\n"
                  "    output_file = _route(output_file)\n", 1)
    t = t.replace("os.makedirs(os.path.dirname(output_file), exist_ok=True)",
                  "os.makedirs(os.path.dirname(_route(output_file)), exist_ok=True)")
    path.write_text(t, encoding="utf-8")


# ------------------------------------------------------------------ main

def main():
    if "--overwrite-zen" not in sys.argv:
        sys.exit("TGmanZen is now the source of the manual (cs/docs, en/docs are edited here).\n"
                 "This script would replace them with the MkDocs repo and undo those edits.\n"
                 "Only if that is really wanted: add --overwrite-zen")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    src = Path(args[0]).resolve()
    sdocs = src / "docs"
    if not (src / "mkdocs.yml").is_file() or not sdocs.is_dir():
        sys.exit(f"{src} does not look like the MkDocs repo (mkdocs.yml + docs/)")
    mk, langs, default, exts, old_bases = read_mkdocs(src)
    others = [l["locale"] for l in langs if l["locale"] != default]
    if len(others) != 1:
        sys.exit("this script handles one default + one other language")
    other = others[0]
    proj = {default: ROOT / default, other: ROOT / other}
    for d in proj.values():
        if not (d / "zensical.toml").is_file():
            sys.exit(f"{d.name}/zensical.toml missing - run tools/migrate_to_projects.py first")
    tab = sdocs / "Manual" / "source" / "tab"

    # 1. fresh trees in .sync/
    shutil.rmtree(WORK, ignore_errors=True)
    new = {l: WORK / l / "docs" for l in proj}
    files = [f for f in sdocs.rglob("*") if f.is_file() and not f.is_relative_to(tab)]
    names = {f.relative_to(sdocs).as_posix() for f in files}
    ref = re.compile(r"(?<=[\w\-])\." + re.escape(other) + r"\.(" + ASSET + r")\b")
    moved = copied = 0
    for f in files:
        rel = f.relative_to(sdocs).as_posix()
        p = Path(rel)
        if f".{other}." in f.name:                       # translation
            moved += 1
            if not DRY:
                target = new[other] / p.with_name(f.name.replace(f".{other}.", ".", 1))
                target.parent.mkdir(parents=True, exist_ok=True)
                if f.suffix == ".md":
                    target.write_bytes(ref.sub(r".\1", f.read_bytes().decode("utf-8")).encode("utf-8"))
                else:
                    shutil.copy2(f, target)
            continue
        if not DRY:
            target = new[default] / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
        if p.with_name(f"{p.stem}.{other}{p.suffix}").as_posix() not in names:
            copied += 1                                  # shared / untranslated
            if not DRY:
                target = new[other] / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, target)
    say(f"{default}: {len(files) - moved} files; {other}: {moved} translated + {copied} shared/untranslated")

    # 2. configs (prepared before anything is replaced)
    nav = mk.get("nav", [])
    toml_default = tomli.loads((proj[default] / "zensical.toml").read_text(encoding="utf-8"))["project"]
    if DRY:
        say("would rewrite nav, exclude_docs and draft_docs in both zensical.toml files")
        say("nothing changed")
        return
    for keep in KEEP:
        for l, d in proj.items():
            if (d / "docs" / keep).exists() and not (new[l] / keep).exists():
                (new[l] / keep).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(d / "docs" / keep, new[l] / keep)
    fixed = apply_fixes([WORK / default, WORK / other])
    for x in fixed:
        say("fix applied:", x)
    # clean URL layout: Manual/CZ/TGZ/X/md/page.md -> TGZ/X/page.md (references rewritten)
    maps = {}
    for code, d in new.items():
        maps[code] = layout.restructure(d, old_bases, log=say)
    nav = layout.map_nav(nav)
    URL_MAP.write_text(json.dumps({c: {o: n for o, n in m.items() if o.endswith((".md", ".html"))}
                                   for c, m in maps.items()}, ensure_ascii=False, indent=0),
                       encoding="utf-8")
    say(f"clean layout: {len(maps[default])} {default} files and {len(maps[other])} {other} files moved")
    fragments, drafts = page_sets(new[default], nav, [new[default]])
    say(f"{len(fragments)} snippet fragments -> exclude_docs, {len(drafts)} unlisted pages -> draft_docs")
    tomls = {}
    for l in langs:
        code = l["locale"]
        n = nav if code == default else translate_nav(nav, l.get("nav_translations") or {})
        tomls[code], added = update_toml(proj[code] / "zensical.toml", n, fragments, drafts,
                                         l.get("site_description") if code == default else None, exts)
        for a in added:
            say(f"{code}/zensical.toml: added Markdown extension {a} (new in mkdocs.yml)")
    plugins = {p if isinstance(p, str) else next(iter(p)) for p in mk.get("plugins", [])} - {"i18n"}
    missing = sorted(plugins - set(toml_default.get("plugins", {})) - {"git-revision-date-localized", "mike", "offline"})
    if missing:
        say("note: mkdocs.yml plugins not in zensical.toml (check by hand):", ", ".join(missing))

    # 3. swap in (rename first: fails cleanly if something holds a file open)
    trash = WORK / "old"
    trash.mkdir(exist_ok=True)
    swaps = [(new[l], proj[l] / "docs") for l in proj]
    if tab.is_dir():
        shutil.copytree(tab, WORK / "tables")
        for g in (WORK / "tables").glob("readXLSXmakeMD*.py"):
            patch_generator(g)
        swaps.append((WORK / "tables", ROOT / "tables"))
    if (src / "overrides").is_dir():
        shutil.copytree(src / "overrides", WORK / "overrides")
        for f in (WORK / "overrides").rglob("*.html"):
            t = f.read_text(encoding="utf-8")
            n = t.replace('data-lang="cs"', 'data-lang="{{ config.theme.language }}"')
            if n != t:
                f.write_text(n, encoding="utf-8")
        swaps.append((WORK / "overrides", ROOT / "overrides"))
    for i, (_, dst) in enumerate(swaps):
        if dst.exists():
            try:
                dst.rename(trash / f"{i}_{dst.name}")
            except OSError as e:
                for j, (_, d) in enumerate(swaps[:i]):         # undo
                    (trash / f"{j}_{d.name}").rename(d)
                sys.exit(f"cannot replace {dst} ({e}). Stop `site.py serve` / editors and retry.")
    for fresh, dst in swaps:
        fresh.rename(dst)
    for code, text in tomls.items():
        (proj[code] / "zensical.toml").write_text(text, encoding="utf-8", newline="\n")
    shutil.rmtree(WORK, ignore_errors=True)
    gi = ROOT / ".gitignore"
    if gi.exists() and ".sync/" not in gi.read_text(encoding="utf-8").splitlines():
        with gi.open("a", encoding="utf-8") as f:
            f.write(".sync/\n")
    say(f"done: {default}/docs, {other}/docs, tables/, overrides/ and both zensical.toml updated "
        f"from {src}. Run `git add -A` to record the changes.")


if __name__ == "__main__":
    main()
