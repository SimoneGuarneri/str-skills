#!/usr/bin/env python3
"""Render a Markdown market report into the A4 HTML template, and to PDF if Playwright is installed.

Usage:
    python build_pdf.py report.md report.html [report.pdf] [--max-pages 4] [--lang en]
    python build_pdf.py --self-test

Markdown supported: # to ### headings, paragraphs, - / 1. lists, | tables |,
> quotes, ``` code fences, **bold**, `code`, [links](url), and a line
`<!-- pagebreak -->` between pages. [REAL] and [ESTIMATED] become label chips.
Only the standard library is needed for HTML; the PDF step needs
`pip install playwright && playwright install chromium`.
"""

import argparse
import html
import pathlib
import re
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "report_template.html"
PAGEBREAK = re.compile(r"^\s*<!--\s*pagebreak\s*-->\s*$", re.M)
NUMERIC = re.compile(r"^[−\-+]?[€$£]?[\d.,]+(%|pt|€|k)?$")


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[(REAL|ESTIMATED)\]", lambda m: f'<span class="tag tag-{m[1].lower()}">{m[1]}</span>', t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
    return t


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_num(c):
    return bool(NUMERIC.match(re.sub(r"[\s*]", "", c)))


def table(lines):
    head, body = cells(lines[0]), [cells(l) for l in lines[2:]]
    # A column is right-aligned when every filled body cell in it is a number.
    num = [all(is_num(r[k]) for r in body if k < len(r) and r[k]) and any(k < len(r) and r[k] for r in body)
           for k in range(len(head))]

    def row(tag, cs):
        attr = [' class="num"' if k < len(num) and num[k] else "" for k in range(len(cs))]
        return "".join(f"<{tag}{a}>{inline(c)}</{tag}>" for a, c in zip(attr, cs))

    out = ["<table><thead><tr>" + row("th", head) + "</tr></thead><tbody>"]
    out += ["<tr>" + row("td", r) + "</tr>" for r in body]
    return "\n".join(out) + "</tbody></table>"


def markdown(md):
    """Minimal Markdown to HTML for the report's own constructs."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j]), quote=False) + "</pre>")
            i = j + 1
        elif m := re.match(r"(#{1,3})\s+(.*)", line):
            n = len(m[1])
            out.append(f"<h{n}>{inline(m[2])}</h{n}>")
            i += 1
        elif line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?[\s:|-]+\|", lines[i + 1]):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            out.append(table(lines[i:j]))
            i = j
        elif re.match(r"\s*([-*]|\d+\.)\s", line):
            tag = "ol" if re.match(r"\s*\d+\.", line) else "ul"
            items = []
            while i < len(lines) and (m := re.match(r"\s*(?:[-*]|\d+\.)\s+(.*)", lines[i])):
                items.append(f"<li>{inline(m[1])}</li>")
                i += 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i].lstrip("> ").rstrip())
                i += 1
            out.append("<blockquote>" + inline(" ".join(quote)) + "</blockquote>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,3}\s|```|\s*\||\s*([-*]|\d+\.)\s|>)", lines[i]):
                para.append(lines[i].strip())
                i += 1
            if not para:  # a line no rule consumed: keep it as text rather than loop forever
                para, i = [line.strip()], i + 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def render_html(md, title="Market research", lang="en"):
    pages = [p for p in PAGEBREAK.split(md) if p.strip()]
    blocks = [
        f'<div class="page">\n{markdown(p)}\n<div class="page-footer"><span>{html.escape(title)}</span>'
        f"<span>{n}</span></div>\n</div>"
        for n, p in enumerate(pages, 1)
    ]
    tpl = TEMPLATE.read_text(encoding="utf-8")
    return tpl.replace("{{lang}}", lang).replace("{{title}}", html.escape(title)).replace("{{pages}}", "\n".join(blocks)), len(pages)


def render_pdf(html_path, pdf_path):
    """Return the list of overflowing pages, or None if Playwright is not available."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri())
        page.emulate_media(media="print")
        # .page has a fixed height and overflow:hidden: excess content would vanish silently.
        overflow = page.evaluate(
            "() => Array.from(document.querySelectorAll('.page'))"
            ".map((el, i) => ({n: i + 1, over: el.scrollHeight - el.clientHeight}))"
            ".filter(x => x.over > 2)"
        )
        page.pdf(path=str(pdf_path), format="A4", print_background=True,
                 margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        browser.close()
    return overflow


NO_PDF = ("PDF skipped: Playwright is not installed "
          "(pip install playwright && playwright install chromium). "
          "Open the HTML in a browser and print to PDF instead.")


def self_test():
    md = (
        "# Flat, Zone - City\n\nGross **€23,954** [REAL] and <b>x</b>\n\n"
        "| Comp | ADR | Occ. |\n|---|---|---|\n| C1 | €94 | 70% |\n| **Median** | **−€1,040** | |\n\n"
        "- one\n- two\n\n<!-- pagebreak -->\n## Page two\n\n1. first\n\n> quoted\n\n"
        "```yaml\nstr_handoff:\n  adr: 94\n```\n\nSee [InsideBnB](https://insideairbnb.com/) [ESTIMATED]\n"
    )
    out, pages = render_html(md, title="Test")
    assert pages == 2 and out.count('class="page"') == 2, pages
    assert "<h1>Flat, Zone - City</h1>" in out
    assert '<span class="tag tag-real">REAL</span>' in out and "tag-estimated" in out
    assert "&lt;b&gt;x&lt;/b&gt;" in out, "raw HTML in Markdown must be escaped"
    assert '<td class="num">€94</td>' in out and "<td>C1</td>" in out and '<th class="num">ADR</th>' in out
    assert '<td class="num"><strong>−€1,040</strong></td>' in out and '<td class="num"></td>' in out
    assert "<ul><li>one</li><li>two</li></ul>" in out and "<ol><li>first</li></ol>" in out
    assert "<blockquote>quoted</blockquote>" in out and "<pre>str_handoff:\n  adr: 94</pre>" in out
    assert '<a href="https://insideairbnb.com/">InsideBnB</a>' in out
    assert "{{" not in out
    assert markdown("|not a table") == "<p>|not a table</p>"
    print("build_pdf.py self-test: HTML ok")
    try:
        import playwright  # noqa: F401
    except ImportError:
        print(NO_PDF)
        return
    with tempfile.TemporaryDirectory() as d:
        h, p = pathlib.Path(d, "t.html"), pathlib.Path(d, "t.pdf")
        h.write_text(out, encoding="utf-8")
        try:
            render_pdf(h, p)
            print(f"PDF ok ({p.stat().st_size // 1024} KB)")
        except Exception as e:  # browser binaries missing is an environment issue, not a script bug
            print(f"PDF skipped: Playwright could not render ({type(e).__name__}: {e})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("markdown", nargs="?")
    ap.add_argument("html", nargs="?")
    ap.add_argument("pdf", nargs="?")
    ap.add_argument("--max-pages", type=int, default=4)
    ap.add_argument("--lang", default="en")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return 0
    if not (args.markdown and args.html):
        ap.error("needs report.md and report.html (and optionally report.pdf)")

    src = pathlib.Path(args.markdown)
    if not src.exists():
        print(f"ERROR: {src} does not exist", file=sys.stderr)
        return 1
    md = src.read_text(encoding="utf-8")
    title = next((l.lstrip("# ").strip() for l in md.splitlines() if l.startswith("# ")), "Market research")
    out, pages = render_html(md, title=title, lang=args.lang)
    html_path = pathlib.Path(args.html)
    html_path.write_text(out, encoding="utf-8")
    print(f"OK  {html_path}  ({pages} page(s))")
    if pages > args.max_pages:
        print(f"WARNING: {pages} pages, over the limit of {args.max_pages}. The report is 3 pages; "
              "a 4th only when the blind-estimate gap exceeds 10% or the user disagrees.", file=sys.stderr)

    if not args.pdf:
        return 0
    pdf_path = pathlib.Path(args.pdf)
    overflow = render_pdf(html_path, pdf_path)
    if overflow is None:
        print(NO_PDF)
        return 0
    print(f"OK  {pdf_path}  ({pdf_path.stat().st_size // 1024} KB)")
    for o in overflow:
        print(f"WARNING: page {o['n']} overflows by {o['over']}px; the excess is cut without error. "
              "Shorten the prose on that page.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
