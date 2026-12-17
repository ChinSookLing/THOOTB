#!/usr/bin/env python3
"""Build UTF-8 plain-text copies of the THOOTB site for simple crawlers.

Reads index.html (decoding HTML character references), the in-page Chinese
dictionary, books/*.md, and docs/*.md. Writes text/, llms.txt, and
llms-full.txt. Does not rewrite visible page copy.

Run from the repository root: python3 scripts/build-text.py
"""

from __future__ import annotations

import html
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
BASE = "https://chinsookling.github.io/THOOTB"
LIMIT = 58_000  # stay under the ~60 KB target

SKIP_IDS = {"pronounce-modal", "seed-widget", "seed-panel", "seed-orb"}
SKIP_TAGS = {"script", "style", "svg", "noscript", "video", "source", "iframe", "button"}
BLOCK_TAGS = {
    "address", "article", "aside", "blockquote", "div", "dl", "fieldset",
    "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5",
    "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section",
    "table", "tbody", "td", "tfoot", "th", "thead", "tr", "ul", "details",
    "summary", "dt", "dd",
}


class Node:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.parent = None

    def append(self, child):
        if isinstance(child, Node):
            child.parent = self
        self.children.append(child)

    def classes(self):
        return set(self.attrs.get("class", "").split())

    def text(self):
        parts = []
        for child in self.children:
            if isinstance(child, str):
                parts.append(child)
            else:
                parts.append(child.text())
        return "".join(parts)


VOID_TAGS = {"br", "hr", "img", "meta", "link", "input", "wbr", "source", "area", "col", "embed"}


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("document", {})
        self.stack = [self.root]
        self.skip_stack = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if self.skip_stack:
            if tag in SKIP_TAGS and tag not in VOID_TAGS:
                self.skip_stack.append(tag)
            return
        if tag in SKIP_TAGS:
            if tag not in VOID_TAGS:
                self.skip_stack.append(tag)
            return
        node = Node(tag, attrs)
        self.stack[-1].append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.skip_stack:
            if tag == self.skip_stack[-1]:
                self.skip_stack.pop()
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.skip_stack or not data:
            return
        self.stack[-1].append(data)

    def handle_startendtag(self, tag, attrs):
        tag = tag.lower()
        if tag in VOID_TAGS or tag in SKIP_TAGS:
            return
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)


def walk(node):
    if isinstance(node, Node):
        yield node
        for child in node.children:
            yield from walk(child)


def find_id(root, eid):
    for el in walk(root):
        if el.attrs.get("id") == eid:
            return el
    return None


def find_class(root, cls):
    for el in walk(root):
        if cls in el.classes():
            return el
    return None


def parse_js_object(src, name):
    start = src.find(f"const {name} = {{")
    if start < 0:
        raise SystemExit(f"missing {name}")
    body = src[start:]
    end = body.find("\n};")
    body = body[: end + 1]
    out = {}
    for key, val in re.findall(r'"((?:[^"\\]|\\.)*)"\s*:\s*"((?:[^"\\]|\\.)*)"', body):
        out[key] = bytes(val, "utf-8").decode("unicode_escape") if "\\" in val else val
    return out


def parse_js_pairs(src, name):
    start = src.find(f"const {name} = [")
    if start < 0:
        raise SystemExit(f"missing {name}")
    body = src[start:]
    end = body.find("\n];")
    body = body[:end]
    pairs = []
    for sel, val in re.findall(r"\['((?:[^'\\]|\\.)*)',\s*'((?:[^'\\]|\\.)*)'\]", body):
        val = val.replace("\\'", "'").replace("\\n", "\n").replace('\\"', '"')
        pairs.append((sel, val))
    return pairs


def element_children(node):
    return [c for c in node.children if isinstance(c, Node)]


def match_atom(el, atom):
    tag = None
    ident = atom
    if ident.startswith("#"):
        return el.attrs.get("id") == ident[1:]
    if ident.startswith("."):
        return ident[1:] in el.classes()
    attr = re.fullmatch(r'\[data-i18n="([^"]+)"\]', ident)
    if attr:
        return el.attrs.get("data-i18n") == attr.group(1)
    if "." in ident:
        tag, cls = ident.split(".", 1)
        return el.tag == tag and cls in el.classes()
    return el.tag == ident


def split_pseudo(part):
    if ":" not in part:
        return part, None
    atom, pseudo = part.split(":", 1)
    return atom, pseudo


def is_pseudo(el, pseudo):
    parent = el.parent
    if parent is None or pseudo is None:
        return True
    siblings = element_children(parent)
    if pseudo == "first-of-type":
        same = [s for s in siblings if s.tag == el.tag]
        return bool(same) and same[0] is el
    if pseudo == "last-of-type":
        same = [s for s in siblings if s.tag == el.tag]
        return bool(same) and same[-1] is el
    m = re.fullmatch(r"nth-child\((\d+)\)", pseudo)
    if m:
        idx = int(m.group(1)) - 1
        return 0 <= idx < len(siblings) and siblings[idx] is el
    return False


def query_all(root, selector):
    parts = selector.strip().split()
    if not parts:
        return []
    cands = [root]
    for i, part in enumerate(parts):
        atom, pseudo = split_pseudo(part)
        nxt = []
        for base in cands:
            scope = walk(base) if i else [base]
            # first part searches the whole tree under root, later parts under each match
            nodes = walk(base) if i else walk(root)
            if i == 0:
                nodes = walk(root)
            else:
                nodes = [n for n in walk(base) if n is not base]
            for el in nodes:
                if not isinstance(el, Node):
                    continue
                if match_atom(el, atom) and is_pseudo(el, pseudo):
                    nxt.append(el)
        # unique, preserve order
        seen = set()
        cands = []
        for el in nxt:
            if id(el) not in seen:
                seen.add(id(el))
                cands.append(el)
    return cands


def parse_fragment(fragment):
    parser = Builder()
    parser.feed("<div>" + fragment + "</div>")
    parser.close()
    wrapper = None
    for child in parser.root.children:
        if isinstance(child, Node) and child.tag == "div":
            wrapper = child
            break
    return wrapper.children if wrapper else []


def replace_children(el, fragment):
    el.children = []
    for child in parse_fragment(fragment):
        el.append(child)


def apply_chinese(root, zh, sections, pools):
    for el in list(walk(root)):
        key = el.attrs.get("data-i18n")
        if key and key in zh:
            el.children = [zh[key]]
    for sel, val in sections:
        for el in query_all(root, sel):
            replace_children(el, val)
    descs = [el for el in walk(root) if "pool-desc" in el.classes()]
    for el, val in zip(descs, pools):
        replace_children(el, val)


def norm_space(text):
    text = text.replace("\xa0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def _gap(prev, nxt):
    if not prev or not nxt:
        return False
    a, b = prev[-1], nxt[0]
    if a.isspace() or b.isspace():
        return False
    ascii_letter = lambda c: ("A" <= c <= "Z") or ("a" <= c <= "z")
    if a in ":;,." and ascii_letter(b):
        return True
    return False


def inline(node):
    parts = []

    def add(text):
        if not text:
            return
        if parts and _gap(parts[-1], text):
            parts.append(" ")
        parts.append(text)

    def rec(n):
        if isinstance(n, str):
            add(n)
            return
        tag = n.tag
        if tag in SKIP_TAGS or n.attrs.get("id") in SKIP_IDS:
            return
        if tag == "br":
            parts.append("\n")
            return
        if tag in {"strong", "b"}:
            inner = inline(n)
            add(f"**{inner}**" if inner else "")
            return
        if tag in {"em", "i"}:
            inner = inline(n)
            add(f"*{inner}*" if inner else "")
            return
        if tag == "code":
            inner = inline(n)
            add(f"`{inner}`" if inner else "")
            return
        for child in n.children:
            rec(child)

    for child in node.children:
        rec(child)
    text = "".join(parts)
    lines = [norm_space(line) for line in text.split("\n")]
    return "\n".join(lines).strip()


def has_block(node):
    for child in node.children:
        if isinstance(child, Node) and child.tag in BLOCK_TAGS and child.tag not in {"span"}:
            if child.tag in {"div", "section", "p", "ul", "ol", "li", "table", "h1", "h2", "h3", "h4", "h5", "h6", "details", "blockquote", "pre"}:
                return True
    return False


def render_table(node):
    rows = []
    for tr in walk(node):
        if tr.tag != "tr":
            continue
        cells = []
        for cell in tr.children:
            if isinstance(cell, Node) and cell.tag in {"td", "th"}:
                cells.append(inline(cell).replace("\n", " ").replace("|", "\\|"))
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    lines = []
    head = rows[0]
    lines.append("| " + " | ".join(head) + " |")
    lines.append("| " + " | ".join("---" for _ in head) + " |")
    for row in rows[1:]:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def render(node, depth=0):
    if not isinstance(node, Node):
        text = norm_space(node)
        return text
    if node.tag in SKIP_TAGS or node.attrs.get("id") in SKIP_IDS or "nav" == node.tag:
        return ""
    if "formula-box" in node.classes():
        body = inline(node)
        return f"```\n{body}\n```" if body else ""
    if node.tag == "table":
        return render_table(node)
    if node.tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
        level = int(node.tag[1])
        title = inline(node)
        return f"{'#' * level} {title}" if title else ""
    if node.tag == "summary":
        title = inline(node)
        return f"### {title}" if title else ""
    if node.tag == "li":
        body = render_children(node).strip()
        if not body:
            return ""
        lines = body.split("\n")
        out = "- " + lines[0]
        for line in lines[1:]:
            out += "\n  " + line
        return out
    if node.tag == "pre":
        return "```\n" + node.text().strip("\n") + "\n```"
    if node.tag == "hr":
        return "---"
    if node.tag in {"p", "blockquote", "figcaption", "dt", "dd"} or (
        node.tag == "div" and not has_block(node)
    ):
        text = inline(node)
        if node.tag == "blockquote" and text:
            return "\n".join("> " + line for line in text.split("\n"))
        return text
    return render_children(node)


def render_children(node):
    chunks = []
    for child in node.children:
        piece = render(child)
        if piece and piece.strip():
            chunks.append(piece.strip())
    return "\n\n".join(chunks)


def tidy(md):
    md = md.replace("\r\n", "\n")
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = "\n".join(line.rstrip() for line in md.split("\n"))
    return md.strip() + "\n"


def split_markdown(md, stem):
    """Split on headings so each part stays under LIMIT bytes."""
    lines = md.split("\n")
    parts = []
    buf = []
    size = 0
    for line in lines:
        encoded = (line + "\n").encode("utf-8")
        if buf and size + len(encoded) > LIMIT and line.startswith("#"):
            parts.append("\n".join(buf).strip() + "\n")
            buf = []
            size = 0
        buf.append(line)
        size += len(encoded)
    if buf and "\n".join(buf).strip():
        parts.append("\n".join(buf).strip() + "\n")
    # hard-split any part that is still too big
    out = []
    for part in parts:
        if len(part.encode("utf-8")) <= LIMIT:
            out.append(part)
            continue
        chunk = []
        size = 0
        for line in part.split("\n"):
            encoded = (line + "\n").encode("utf-8")
            if chunk and size + len(encoded) > LIMIT:
                out.append("\n".join(chunk).strip() + "\n")
                chunk = []
                size = 0
            chunk.append(line)
            size += len(encoded)
        if chunk:
            out.append("\n".join(chunk).strip() + "\n")
    named = []
    total = len(out)
    for i, part in enumerate(out, 1):
        name = stem if total == 1 else f"{stem}-part-{i:02d}"
        note = f"Source part: {i} of {total}\n\n" if total > 1 else ""
        named.append((name, note + part))
    merged = []
    for name, part in named:
        if merged and len(part.encode("utf-8")) < 2000:
            prev_name, prev = merged[-1]
            if len(prev.encode("utf-8")) + len(part.encode("utf-8")) <= LIMIT:
                merged[-1] = (prev_name, prev.rstrip() + "\n\n" + part)
                continue
        merged.append((name, part))
    if len(merged) == 1:
        only = re.sub(r"^Source part: \d+ of \d+\n\n", "", merged[0][1])
        return [(stem, only)]
    return merged


def section_markdown(node, source):
    body = tidy(render(node))
    source = re.sub(r"\s+", " ", source).strip()
    return f"Source: {source}\n\n" + body


def inner_details(container):
    found = []
    for el in walk(container):
        if el.tag != "details":
            continue
        if "conversation-card" in el.classes():
            continue
        summary = next((c for c in el.children if isinstance(c, Node) and c.tag == "summary"), None)
        title = inline(summary) if summary else "section"
        found.append((title, el))
    return found


def slug(title):
    title = title.split("\n")[0]
    found = re.search(r"Exchange\s+(\d+)", title, re.I)
    if found:
        return f"exchange-{found.group(1)}"
    if title.lower().startswith("prologue"):
        return "prologue"
    title = re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-").lower()
    return title[:60] or "section"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def load_tree():
    raw = INDEX.read_text(encoding="utf-8")
    parser = Builder()
    parser.feed(raw)
    parser.close()
    return raw, parser.root


def collect_sections(root):
    items = []
    hero = find_class(root, "hero")
    if hero:
        items.append(("hero", "index.html .hero", hero))
    ids = [
        "the-question", "why", "questions", "pacing-quote", "what", "pacing-bridge",
        "four-pools", "chi", "dashboard", "validation", "pacing-gov", "governance",
        "principles", "expansion", "ai-audit", "symphony", "pilot", "equation",
        "decision-makers", "simulator", "accounting", "audit", "deployment",
        "books", "policy",
    ]
    for eid in ids:
        el = find_id(root, eid)
        if el:
            items.append((eid, f"index.html#{eid}", el))
    h2 = find_id(root, "open-source-h2")
    if h2 and h2.parent:
        items.append(("open-source", "index.html#open-source-h2", h2.parent))
    footer = next((el for el in walk(root) if el.tag == "footer"), None)
    if footer:
        items.append(("footer", "index.html footer", footer))
    return items


def emit_index(root, lang, files):
    conv = find_id(root, "conversation")
    for key, source, node in collect_sections(root):
        md = section_markdown(node, f"{source} [{lang}]")
        for name, part in split_markdown(md, key):
            rel = f"text/{lang}/{name}.md"
            write(ROOT / rel, part)
            files.append(rel)
    if not conv:
        return
    intro_children = []
    # intro is the conversation section minus the exchange details bodies' duplication:
    # write a short header file from content before #conversation-list
    listing = find_id(conv, "conversation-list")
    if listing and listing.parent:
        # clone-like: render conversation but stop by temporarily removing the list
        saved = listing.parent.children
        listing.parent.children = [c for c in saved if c is not listing]
        md = section_markdown(conv, f"index.html#conversation intro [{lang}]")
        listing.parent.children = saved
        for name, part in split_markdown(md, "conversation-intro"):
            rel = f"text/{lang}/{name}.md"
            write(ROOT / rel, part)
            files.append(rel)
    for title, el in inner_details(conv):
        md = section_markdown(el, f"index.html#conversation {title} [{lang}]")
        stem = "conversation-" + slug(title)
        for name, part in split_markdown(md, stem):
            rel = f"text/{lang}/{name}.md"
            write(ROOT / rel, part)
            files.append(rel)


def emit_markdown_sources(files):
    jobs = []
    for path in sorted((ROOT / "books").glob("Book_*.md")):
        jobs.append((path, f"text/books/{path.stem.lower()}"))
    for path in sorted((ROOT / "docs").glob("*.md")):
        jobs.append((path, f"text/docs/{path.stem}"))
    jobs.append((ROOT / "simulator" / "SIMULATOR.md", "text/simulator"))
    jobs.append((ROOT / "accounting" / "ACCOUNTING.md", "text/accounting"))
    for path, stem in jobs:
        text = path.read_text(encoding="utf-8")
        rel_src = path.relative_to(ROOT).as_posix()
        md = f"<!-- source: {rel_src} -->\n\n" + text.strip() + "\n"
        for name, part in split_markdown(md, Path(stem).name):
            rel = str(Path(stem).parent / f"{name}.md")
            write(ROOT / rel, part)
            files.append(rel)


def first_heading(md):
    banned = ("validat", "100% accurate", "peer-reviewed", "首创")
    for line in md.splitlines():
        line = line.strip()
        if not line or line.startswith("Source:") or line.startswith("<!--"):
            continue
        if line.startswith("#"):
            line = line.lstrip("#").strip()
        low = line.lower()
        if any(word in low or word in line for word in banned):
            continue
        return line[:180]
    return "Plain-text extract"


def build_llms(files):
    lines = []
    lines.append("# THOOTB")
    lines.append("")
    lines.append(
        "> THOOTB (THink Out Of The Box) is an open civilization continuity framework by Chin Sook Ling (Tuzi). "
        "It explores how circulation, contribution, and resource memory can replace accumulation-driven scarcity. "
        "It is mathematically modelled and computationally tested in simulation. "
        "THOOTB has not yet been proven to work. License: CC BY 4.0."
    )
    lines.append("")
    lines.append(
        "Four pools work together. D-Pool (Daily Distribution) gives every citizen TH 1,000 at 00:00; "
        "the unspent balance returns at 23:59, so personal accumulation is architecturally impossible. "
        "R-Pool tracks material resources. FG-Pool is the foreign gateway. G-Pool is the global strategic reserve. "
        "The published page says the system self-repairs when CHI ≥ 0.70 and Production ≥ 40%. "
        "Three departments are separate: TRD (record only), TAD (analysis only), TIAD (recommend only). "
        "The ONE Equation is S = min(Stock Margin, FX Margin) ≥ 0. "
        "In all 3,520 simulated runs, S ≥ 0 matched Zone survival without exception — a simulation result, not a proof."
    )
    lines.append("")
    lines.append(
        "The files below are plain-text copies of this site. Chinese is UTF-8. "
        "Simplified and Traditional characters are left as they are published. "
        "Wording is the site's own wording."
    )
    lines.append("")

    def section(title, rels):
        if not rels:
            return
        lines.append(f"## {title}")
        lines.append("")
        for rel in rels:
            text = (ROOT / rel).read_text(encoding="utf-8")
            hint = first_heading(text)
            lines.append(f"- [{rel}]({BASE}/{rel}): {hint}")
        lines.append("")

    lines.append("## Pages")
    lines.append("")
    pages = [
        ("/", "Home page (index.html)."),
        ("/ai.html", "Plain HTML page for AI readers: the same summary, key facts, and link lists as llms.txt."),
        ("/simulator.html", "Live simulator page."),
        ("/accounting.html", "Zone accounting page."),
        ("/books/Book_2.md", "Book 2 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_3.md", "Book 3 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_4.md", "Book 4 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_5.md", "Book 5 source markdown."),
        ("/books/Book_6.md", "Book 6 source markdown."),
        ("/books/Book_7.md", "Book 7 source markdown."),
        ("/books/Book_8.md", "Book 8 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_9.md", "Book 9 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_10.md", "Book 10 source markdown."),
        ("/books/Book_11.md", "Book 11 source markdown (long; split copies are under text/books/)."),
        ("/books/Book_12.md", "Book 12 source markdown."),
        ("/docs/book-map.md", "Map of the book series."),
        ("/docs/four-pools.md", "Four-pool notes."),
        ("/docs/one-equation.md", "ONE Equation notes."),
        ("/docs/terminology.md", "Terminology notes."),
        ("/README.md", "Repository overview."),
        ("/llms-full.txt", "All plain-text extracts concatenated: English page, Chinese page, then books and docs."),
    ]
    for path, desc in pages:
        lines.append(f"- [{path}]({BASE}{path}): {desc}")
    lines.append("")

    en = [f for f in files if f.startswith("text/en/")]
    zh = [f for f in files if f.startswith("text/zh/")]
    books = [f for f in files if f.startswith("text/books/")]
    docs = [f for f in files if f.startswith("text/docs/") or f in {"text/simulator.md", "text/accounting.md"}]
    section("English page text", en)
    section("Chinese page text", zh)
    section("Books, docs, simulator, and accounting (plain text)", docs + books)
    text = "\n".join(lines).rstrip() + "\n"
    # The index itself must not introduce the forbidden claim words.
    banned = ["100% accurate", "peer-reviewed", "首创", "computationally validated", "computationally-validated"]
    for word in banned:
        if word in text:
            raise SystemExit(f"llms.txt contains forbidden wording: {word}")
    write(ROOT / "llms.txt", text)


def esc(text):
    """Escape markup only. Leave apostrophes and Chinese as real characters."""
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write_ai_page():
    """Plain HTML mirror of llms.txt, plus the key facts in the page body."""
    text = (ROOT / "llms.txt").read_text(encoding="utf-8")
    blocks = re.split(r"\n(?=## )", text)
    intro = blocks[0].strip()
    lines = intro.splitlines()
    title = lines[0].lstrip("# ").strip()
    quote = []
    rest = []
    for line in lines[1:]:
        if line.startswith(">"):
            quote.append(line.lstrip("> ").strip())
        elif line.strip():
            rest.append(line.strip())
    parts = []
    parts.append("<!DOCTYPE html>")
    parts.append('<html lang="en">')
    parts.append("<head>")
    parts.append('<meta charset="UTF-8">')
    parts.append('<meta name="viewport" content="width=device-width, initial-scale=1">')
    parts.append("<title>THOOTB for AI readers</title>")
    parts.append("<style>")
    parts.append("body{margin:0;background:#fff;color:#0f172a;font-family:system-ui,sans-serif;line-height:1.55}")
    parts.append("main{max-width:42rem;margin:0 auto;padding:1.25rem 1rem 3rem}")
    parts.append("h1{font-size:1.7rem;line-height:1.2;margin:0 0 .75rem}")
    parts.append("h2{font-size:1.15rem;margin:1.75rem 0 .5rem}")
    parts.append("a{color:#075985}")
    parts.append(".summary{border-left:3px solid #94a3b8;margin:0 0 1rem;padding:.1rem 0 .1rem .8rem;color:#334155}")
    parts.append("ul{padding-left:1.15rem}li{margin:.35rem 0}")
    parts.append("</style>")
    parts.append("</head>")
    parts.append("<body>")
    parts.append("<main>")
    parts.append(f"<h1>{esc(title)}</h1>")
    if quote:
        parts.append(f"<p class=\"summary\">{esc(' '.join(quote))}</p>")
    for para in rest:
        parts.append(f"<p>{esc(para)}</p>")
    parts.append("<h2>Key facts</h2>")
    parts.append("<p>These facts are copied from the published site. A reader that does not follow links still has them here.</p>")
    parts.append("<ul>")
    facts = [
        "Author: Chin Sook Ling (Tuzi). License: CC BY 4.0. THOOTB has not yet been proven to work. It is mathematically modelled and computationally tested in simulation.",
        "D-Pool, Daily Distribution Pool (每日流通池): every citizen receives TH 1,000 at 00:00. Unspent balance returns at 23:59. Accumulation is architecturally impossible.",
        "R-Pool, Resource Tracking Pool (物資記錄池): tracks material resources.",
        "FG-Pool, Foreign Gateway Pool (金融氣密艙): the foreign gateway between the internal economy and outside currency.",
        "G-Pool, Global Strategic Reserve (戰略儲備池): the global strategic reserve.",
        "The published page says the system self-repairs when CHI ≥ 0.70 and Production ≥ 40%.",
        "Three departments stay separate: TRD (record only), TAD (analysis only), TIAD (recommend only).",
        "ONE Equation: S = min(Stock Margin, FX Margin) ≥ 0. In all 3,520 simulated runs, S ≥ 0 matched Zone survival without exception — a simulation result, not a proof.",
        "D&R — Demolish and Recycle · 拆除与回收. This expansion appears in Night Balcony Talks with Kimi, Exchange 2, Chapter 6, The First Buildable Brick, in the GPT quote.",
    ]
    for fact in facts:
        parts.append(f"<li>{esc(fact)}</li>")
    parts.append("</ul>")
    for block in blocks[1:]:
        section_lines = block.strip().splitlines()
        if not section_lines:
            continue
        heading = section_lines[0].lstrip("# ").strip()
        parts.append(f"<h2>{esc(heading)}</h2>")
        parts.append("<ul>")
        for line in section_lines[1:]:
            m = re.match(r"- \[(.+?)\]\((.+?)\): (.*)", line.strip())
            if not m:
                continue
            label, url, desc = m.groups()
            parts.append(
                f"<li><a href=\"{esc(url)}\">{esc(label)}</a>: {esc(desc)}</li>"
            )
        parts.append("</ul>")
    parts.append("</main>")
    parts.append("</body>")
    parts.append("</html>")
    write(ROOT / "ai.html", "\n".join(parts) + "\n")


def build_full(files):
    chunks = ["# THOOTB full plain text\n", "English page text, then Chinese page text, then books and docs.\n"]
    order = (
        [f for f in files if f.startswith("text/en/")]
        + [f for f in files if f.startswith("text/zh/")]
        + [f for f in files if f.startswith("text/docs/") or f in {"text/simulator.md", "text/accounting.md"}]
        + [f for f in files if f.startswith("text/books/")]
    )
    for rel in order:
        chunks.append(f"\n\n----- {rel} -----\n\n")
        chunks.append((ROOT / rel).read_text(encoding="utf-8"))
    write(ROOT / "llms-full.txt", "".join(chunks).lstrip("\n") if False else "".join(chunks))


def main():
    text_root = ROOT / "text"
    if text_root.exists():
        shutil.rmtree(text_root)
    raw, root_en = load_tree()
    zh = parse_js_object(raw, "ZH")
    sections = parse_js_pairs(raw, "ZH_SECTIONS")
    _, root_zh = load_tree()
    pools = re.findall(r"const ZH_POOLS = \[(.*?)\];", raw, re.S)
    pool_vals = re.findall(r"'((?:[^'\\]|\\.)*)'", pools[0]) if pools else []
    pool_vals = [v.replace("\\'", "'") for v in pool_vals]
    apply_chinese(root_zh, zh, sections, pool_vals)
    files = []
    emit_index(root_en, "en", files)
    emit_index(root_zh, "zh", files)
    emit_markdown_sources(files)
    files = sorted(set(files))
    build_llms(files)
    write_ai_page()
    build_full(files)
    print(f"wrote {len(files)} text files, llms.txt, llms-full.txt")
    for rel in files:
        size = (ROOT / rel).stat().st_size
        if size > 62_000:
            print(f"OVER {size} {rel}")


if __name__ == "__main__":
    main()
