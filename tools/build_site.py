"""Render the Markdown course as portable, local-first GitHub Pages HTML."""
import argparse
from html import escape
from pathlib import Path
import re

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REPO = "https://github.com/shakthisravanth/core-java-from-scratch"
SITE = "https://shakthisravanth.github.io/core-java-from-scratch/"
CHAPTERS = sorted((ROOT / "chapters").glob("*/README.md"))
PAGES = {ROOT / "README.md": "index.html", ROOT / "START_HERE.md": "start.html",
         ROOT / "QUICK_REFERENCE.md": "reference.html"}
for chapter in CHAPTERS:
    for stem, prefix in (("README", "lesson"), ("practice", "practice"), ("solution", "solution")):
        PAGES[chapter.with_name(stem + ".md")] = f"{prefix}-{chapter.parent.name[:2]}.html"


def page(title, body, home=False):
    redirect = """<script>
    if (/^#[A-Z][a-zA-Z0-9]+$/.test(location.hash)) location.replace('player.html' + location.hash)
    </script>""" if home else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Core Java</title>
<link rel="stylesheet" href="course.css">{redirect}</head>
<body><header><nav><a class="brand" href="index.html">Core Java</a>
<a href="start.html">Setup</a><a href="index.html#chapters">Chapters</a>
<a href="reference.html">Reference</a><a href="player.html">Player</a></nav></header>
<main class="{'home' if home else 'lesson'}">{body}</main>
<footer>J Shakthi Sravanth · <a href="{REPO}">Source on GitHub</a></footer></body></html>
"""


def homepage():
    body = """<section class="hero"><div><p class="tag">J Shakthi Sravanth</p>
<h1>Core Java<br>from scratch</h1>
<p>Write your first program, watch each statement run and build a student registry in 24 chapters.</p>
<a class="cta" href="start.html">Start learning →</a></div>
<aside><a href="player.html#ClassMarks">Explore the array example ↗</a>
<pre>int[] marks = {78, 90, 65, 82};</pre>
<div class="cells">""" + "".join(f'<span><small>[{i}]</small>{v}</span>' for i, v in enumerate((78,90,65,82))) + """
</div><p>Which index holds the highest mark?</p></aside></section>
<h2 id="chapters">Course chapters</h2>"""
    groups = {1:"Language basics", 9:"Objects and design", 15:"Reliability and concurrency",
              18:"Generics and collections", 24:"Final project"}
    for i, chapter in enumerate(CHAPTERS, 1):
        if i in groups:
            if i > 1:
                body += "</div>"
            body += f'<h3>{groups[i]}</h3><div class="grid">'
        title = chapter.read_text().splitlines()[0].split(". ",1)[-1]
        body += f'<a href="{PAGES[chapter]}"><b>{i:02}</b>{escape(title)}</a>\n'
    return page("Course", body + "</div>", True)


def render(path):
    def link(match):
        url = match[1]
        if url.startswith(SITE):
            dest = url[len(SITE):] or "index.html"
        elif url.startswith(("https:", "http:", "#")):
            dest = url
        else:
            name, sep, anchor = url.partition("#")
            target = (path.parent / name).resolve()
            dest = PAGES.get(target, REPO + "/blob/main/" + target.relative_to(ROOT).as_posix())
            dest += sep + anchor
        return f'href="{dest}"'

    source = path.read_text()
    title = source.splitlines()[0][2:]
    # The hosted player includes the same animation. Keep the text trace alongside it.
    source = re.sub(r"<details>\s*<summary>Watch the repeating diagram</summary>.*?</details>", "", source, flags=re.S)
    source = re.sub(r"<!-- course-visual.*?-->", "", source)
    source = source.replace("<details>", '<details markdown="1">')
    source = re.sub(r"^### Example (\d): (\w+)$", r"### Example \1 · \2 {#\2}", source, flags=re.M)
    html = markdown.markdown(source, extensions=["tables", "fenced_code", "md_in_html", "attr_list", "toc"])
    html = re.sub(r'href="([^"]+)"', link, html)
    html = html.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    html = html.replace('<a href="player.html#', '<a class="cta" href="player.html#')
    return page(title, html)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, name in PAGES.items():
        content = homepage() if name == "index.html" else render(path)
        dest = DOCS / name
        if args.check:
            if not dest.exists() or dest.read_text() != content:
                raise SystemExit(f"Regenerate {name} with python3 tools/build_site.py")
        else:
            dest.write_text(content)
    print(f"{len(PAGES)} course pages ready")


if __name__ == "__main__":
    main()
