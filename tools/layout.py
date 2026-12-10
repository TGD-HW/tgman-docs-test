"""Clean URL layout for the manual (used by tools/sync_from_mkdocs.py).

    Manual/CZ/TGZ/TGZ-D-48-13_26/md/param.md  ->  TGZ/TGZ-D-48-13_26/param.md
    Manual/CZ/TGZ/TGZ-D-48-13_26/img/x.webp   ->  TGZ/TGZ-D-48-13_26/img/x.webp
    Manual/source/md/commonHW_DI.md           ->  common/commonHW_DI.md
    Manual/source/img/x.svg                   ->  common/img/x.svg

so pages are served as /docs/cs/TGZ/TGZ-D-48-13_26/param/ instead of
/tgmanGH/Manual/CZ/TGZ/TGZ-D-48-13_26/md/param.html.

restructure() moves the files of one docs tree and rewrites every reference:
  * Markdown links and images  ](path)  and  [id]: path   - relative to the Markdown file
  * raw HTML  src="..." / href="..."                       - Zensical treats these like Markdown
    (relative to the Markdown file); old links to page.html become page.md
  * snippets  --8<-- "path"                                 - become docs-relative, so
    pymdownx.snippets needs base_path = ["docs"]
Snippet fragments are rewritten for the pages that include them (their paths are resolved
relative to the including page, not the fragment's own folder).
"""
import os
import posixpath as pp
import re
from collections import Counter, defaultdict
from pathlib import Path

MD_REF = re.compile(r'(\]\(\s*<?)([^)<>"\n]+?)(>?\s*(?:"[^"]*"\s*)?\))')   # paths may contain spaces
MD_DEF = re.compile(r"^(\s{0,3}\[[^\]]+\]:\s*<?)(\S+?)(>?(?:\s|$))", re.M)
HTML_REF = re.compile(r"""(\b(?:src|href)\s*=\s*["'])([^"']+)(["'])""")
SNIPPET = re.compile(r'(--8<--\s*")([^"]+)(")')


def new_path(rel):
    """Old docs-relative path -> new docs-relative path."""
    p = rel.split("/")
    if p[:2] == ["Manual", "CZ"]:
        p = p[2:]
    elif p[:2] == ["Manual", "source"]:
        p = ["common"] + p[2:]
    elif p[:1] == ["Manual"]:
        p = ["common"] + p[1:]
    p = [x for i, x in enumerate(p) if not (x == "md" and i < len(p) - 1)]
    return "/".join(p)


def page_url_dir(md_rel):
    """Folder a browser sees for a page with clean URLs: a/b/page.md -> a/b/page, a/index.md -> a."""
    stem = pp.splitext(md_rel)[0]
    return pp.dirname(md_rel) if pp.basename(stem) == "index" else stem


def _split(url):
    m = re.match(r"([^#?]*)(.*)$", url)
    return m.group(1), m.group(2)


def _skip(url):
    return (not url or url.startswith(("#", "/", "mailto:", "tel:", "data:", "javascript:", "{{"))
            or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url) is not None)


def restructure(docs, old_bases, log=print):
    """Move the files of `docs` to the clean layout and rewrite references.

    old_bases: snippet base paths as docs-relative folders (old layout).
    Returns {old_rel: new_rel} for every file.
    """
    docs = Path(docs)
    files = sorted(f.relative_to(docs).as_posix() for f in docs.rglob("*") if f.is_file())
    fileset = set(files)
    dirset = {pp.dirname(f) for f in files}
    mapping = {f: new_path(f) for f in files}
    md = [f for f in files if f.endswith(".md")]
    text = {f: (docs / f).read_bytes().decode("utf-8") for f in md}

    def snippet_target(name):
        name = name.split(":")[0]
        for b in old_bases:
            cand = pp.normpath(pp.join(b, name))
            if cand in fileset:
                return cand
        return None

    # who includes whom (fragments are resolved in the context of their including pages)
    included_by = defaultdict(set)
    for f in md:
        for m in SNIPPET.finditer(text[f]):
            t = snippet_target(m.group(2))
            if t:
                included_by[t].add(f)

    def contexts(f, seen=()):
        """Pages whose folder decides how f's relative paths resolve."""
        out = {f}
        for inc in included_by.get(f, ()):
            if inc not in seen:
                out |= contexts(inc, seen + (f,))
        return out

    def exists(old_target):
        return old_target in fileset or old_target in dirset or (
            old_target.endswith(".html") and old_target[:-5] + ".md" in fileset)

    def new_target(old_target, raw):
        if old_target in mapping:
            return mapping[old_target]
        if raw and old_target.endswith(".html") and old_target[:-5] + ".md" in mapping:
            return mapping[old_target[:-5] + ".md"]       # Zensical turns page.md into a clean URL
        return new_path(old_target)                                     # a folder

    conflicts = Counter()

    def rewrite(f, url, raw):
        path, tail = _split(url)
        if _skip(url) or not path:
            return url
        results = Counter()
        for c in contexts(f):
            base_old = pp.dirname(c)                   # old .html URLs: page dir == file dir
            old_target = pp.normpath(pp.join(base_old, path))
            if not exists(old_target):
                continue
            nt = new_target(old_target, raw)
            base_new = pp.dirname(mapping[c])
            rel = pp.relpath(nt.rstrip("/") or ".", base_new or ".")
            if nt.endswith("/") and not rel.endswith("/"):
                rel += "/"
            results[rel] += 1
        if not results:
            return url                                 # already broken, leave it
        if len(results) > 1:
            conflicts[f] += 1
        return results.most_common(1)[0][0] + tail

    for f in md:
        t = text[f]
        t = SNIPPET.sub(lambda m: m.group(1) + (
            mapping[snippet_target(m.group(2))] + m.group(2)[len(m.group(2).split(":")[0]):]
            if snippet_target(m.group(2)) else m.group(2)) + m.group(3), t)
        t = MD_REF.sub(lambda m: m.group(1) + rewrite(f, m.group(2), False) + m.group(3), t)
        t = MD_DEF.sub(lambda m: m.group(1) + rewrite(f, m.group(2), False) + m.group(3), t)
        t = HTML_REF.sub(lambda m: m.group(1) + rewrite(f, m.group(2), True) + m.group(3), t)
        text[f] = t

    # move everything
    tmp = docs.with_name(docs.name + ".restructure")
    os.rename(docs, tmp)
    for old, new in mapping.items():
        dst = docs / new
        dst.parent.mkdir(parents=True, exist_ok=True)
        if old in text:
            dst.write_bytes(text[old].encode("utf-8"))
        else:
            os.replace(tmp / old, dst)
    import shutil
    shutil.rmtree(tmp)
    for f, n in conflicts.items():
        log(f"[layout] {f}: {n} path(s) resolve differently for different including pages")
    return mapping


def map_nav(nav):
    out = []
    for item in nav:
        if isinstance(item, dict):
            out.append({k: map_nav(v) if isinstance(v, list) else
                        (new_path(v) if not re.match(r"^[a-z]+:", v) else v) for k, v in item.items()})
        else:
            out.append(new_path(item) if isinstance(item, str) and not re.match(r"^[a-z]+:", item) else item)
    return out
