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


def page(title, body, home=False, active="", data_script=None):
    redirect = """<script>
    if (/^#[A-Z][a-zA-Z0-9]+$/.test(location.hash)) location.replace('player.html' + location.hash)
    </script>""" if home else ""
    theme_init = """<script>
    try{if(localStorage.getItem('corejava-theme')==='light')document.documentElement.dataset.theme='light'}catch(e){}
    </script>"""
    ui_script = """<script>
    (function(){var b=document.getElementById('theme-toggle'),r=document.documentElement;
    function s(){b.textContent=r.dataset.theme==='light'?'Dark':'Light'}
    s();b.onclick=function(){var l=r.dataset.theme==='light';
    if(l){delete r.dataset.theme;try{localStorage.setItem('corejava-theme','dark')}catch(e){}}
    else{r.dataset.theme='light';try{localStorage.setItem('corejava-theme','light')}catch(e){}}s()};
    if(!navigator.clipboard)return;
    document.querySelectorAll('main pre').forEach(function(p){
      if(p.closest('aside'))return;
      var w=document.createElement('div');w.className='code-wrap';
      p.parentNode.insertBefore(w,p);w.appendChild(p);
      var c=document.createElement('button');c.type='button';c.className='copy-btn';c.textContent='Copy';
      c.onclick=function(){navigator.clipboard.writeText(p.textContent).then(function(){
        c.textContent='Copied';setTimeout(function(){c.textContent='Copy'},1400);
      })};
      w.appendChild(c);
    })})();
    </script>"""
    def nav_link(href, label, key):
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    inline_scripts = (
        f'<script src="{data_script}" defer></script><script src="inline-player.js" defer></script>'
        if 'class="inline-lab"' in body and data_script else ""
    )
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Core Java</title>
<link rel="stylesheet" href="course.css">{theme_init}{redirect}</head>
<body><a class="skip-link" href="#content">Skip to content</a><header><nav aria-label="Course"><a class="brand" href="index.html">Core Java</a>
{nav_link("start.html", "Setup", "setup")}{nav_link("index.html#chapters", "Chapters", "chapters")}
{nav_link("reference.html", "Reference", "reference")}{nav_link("player.html", "Player", "player")}
<button class="theme-btn" id="theme-toggle" type="button" aria-label="Toggle color theme">Light</button></nav></header>
<main id="content" class="{'home' if home else 'lesson'}">{body}</main>
<footer><span>J Shakthi Sravanth · Beginner-friendly Core Java</span><a href="{REPO}">Source on GitHub ↗</a></footer>{ui_script}{inline_scripts}</body></html>
"""


def homepage():
    body = """<section class="hero"><div><p class="tag">24 Chapters · Execution Lab · Free</p>
<h1>Core Java<br><span>from scratch</span></h1>
<p>Write your first program, watch each statement run step by step, and build a student registry from the ground up.</p>
<div class="hero-actions"><a class="cta" href="start.html">Start learning →</a><a class="cta-secondary" href="player.html">Open Execution Lab</a></div></div>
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
    return page("Course", body + "</div>", True, "chapters")


def inline_lab(example):
    return (
        f'<div class="inline-lab" data-example="{example}" hidden>'
        f'<div class="lab-head">'
        f'<strong class="lab-title">{example}.java</strong>'
        f'<label class="lab-zoom"><input type="checkbox" class="lab-zoom-input"> Enlarge diagram</label>'
        f'<a class="lab-pop" href="player.html#{example}">Full lab ↗</a></div>'
        f'<div class="lab-view"></div>'
        f'<div class="lab-controls" role="group" aria-label="Playback">'
        f'<button type="button" class="lab-prev">← Back</button>'
        f'<button type="button" class="lab-play">Play</button>'
        f'<button type="button" class="lab-next">Next →</button>'
        f'<button type="button" class="lab-replay">Replay step</button>'
        f'<button type="button" class="lab-reset">Restart</button>'
        f'<select class="lab-speed" aria-label="Playback speed">'
        f'<option value=".5">0.5×</option><option value="1" selected>1×</option><option value="1.5">1.5×</option>'
        f'</select></div>'
        f'<input type="range" class="lab-seek" min="0" value="0" aria-label="Step">'
        f'<div class="lab-status" aria-live="polite">'
        f'<code class="lab-code"></code><p class="lab-explain"></p><p class="lab-changes"></p>'
        f'<div class="lab-state"></div>'
        f'<div class="lab-io lab-input-panel" hidden><b>Recorded input</b><pre class="lab-input"></pre></div>'
        f'<div class="lab-io lab-output-panel" hidden><b>Recorded program output</b><pre class="lab-output"></pre></div>'
        f'</div></div>'
    )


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
    if path.name == "README.md" and path.parent.parent.name == "chapters":
        html = re.sub(
            r'<p><a class="cta" href="player\.html#([A-Za-z0-9_]+)">.*?</a></p>',
            lambda m: inline_lab(m.group(1)),
            html,
        )
    active = "setup" if path.name == "START_HERE.md" else ("reference" if path.name == "QUICK_REFERENCE.md" else "chapters")
    data_script = f"data/chapter-{path.parent.name[:2]}.js" if 'class="inline-lab"' in html else None
    return page(title, html, active=active, data_script=data_script)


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
