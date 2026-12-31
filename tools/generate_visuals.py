#!/usr/bin/env python3
"""Build editable, self-contained SVG walkthroughs and their chapter README links.

Edit fundamentals_visuals.json (01–08), advanced_visuals.json (09–24), or course_visuals.json (banner),
then run this script. No image tools, network calls,
JavaScript, third-party packages or external image services are needed.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree
from xml.sax.saxutils import escape, quoteattr
import trace_visuals
import player

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "tools" / "course_visuals.json"
WIDTH = 960
MARGIN = 34
FONT = "system-ui,-apple-system,BlinkMacSystemFont,Segoe UI,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
BEGIN = "<!-- course-visual:start -->"
END = "<!-- course-visual:end -->"

def safe(value):
    return escape(str(value))

def attr(value):
    return quoteattr(str(value))

def text(x, y, value, color, size=18, weight=400, anchor="start", mono=False):
    return (f'<text x="{x:g}" y="{y:g}" fill="{color}" font-family="{MONO if mono else FONT}" '
            f'font-size="{size:g}" font-weight="{weight}" text-anchor="{anchor}">{safe(value)}</text>')

def fit(value, available, standard, mono=False, minimum=12):
    """Conservatively size long text within a card; text stays live in the SVG."""
    length = max(1, len(str(value)))
    factor = 0.64 if mono else 0.59
    return max(minimum, min(standard, int(available / (length * factor))))

def rect(x, y, w, h, *, fill, stroke="none", radius=12, width=1):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius:g}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width:g}"/>')

def positions(scene):
    nodes = scene["nodes"]
    layout = scene["layout"]
    n = len(nodes)
    if layout in ("flow", "array"):
        if not 2 <= n <= 5:
            raise ValueError("flow/array requires 2 to 5 nodes")
        gap = 24 if layout == "flow" else 14
        width = (WIDTH - 2 * MARGIN - (n - 1) * gap) / n
        return [(MARGIN + i * (width + gap), 106, width, 139) for i in range(n)], 320
    if layout == "grid":
        if n != 4:
            raise ValueError("grid requires four nodes")
        width = (WIDTH - 2 * MARGIN - 24) / 2
        return [(MARGIN + (i % 2) * (width + 24), 106 + (i // 2) * 133, width, 115)
                for i in range(n)], 428
    if layout == "rows":
        if not 2 <= n <= 5:
            raise ValueError("rows requires 2 to 5 nodes")
        return [(MARGIN, 105 + i * 85, WIDTH - 2 * MARGIN, 73) for i in range(n)], 105 + (n - 1) * 85 + 148
    if layout == "split":
        if n != 3:
            raise ValueError("split requires a source and two targets")
        return [(45, 178, 306, 123), (560, 106, 366, 122), (560, 250, 366, 122)], 452
    if layout == "hub":
        if n not in (3, 4):
            raise ValueError("hub requires a source and two or three targets")
        count = n - 1
        gap = 18
        width = (WIDTH - 2 * MARGIN - (count - 1) * gap) / count
        return [(319, 106, 322, 112)] + [(MARGIN + i * (width + gap), 268, width, 120)
                                       for i in range(count)], 466
    if layout == "timeline":
        if n != 4:
            raise ValueError("timeline requires start, wait, continue and worker nodes")
        return [(MARGIN, 108, 268, 115), (346, 108, 268, 115), (658, 108, 268, 115),
                (346, 257, 268, 115)], 448
    raise ValueError(f"Unknown layout: {layout}")

def center_left(b):
    x, y, w, h = b
    return x, y + h / 2

def center_right(b):
    x, y, w, h = b
    return x + w, y + h / 2

def top(b):
    x, y, w, h = b
    return x + w / 2, y

def bottom(b):
    x, y, w, h = b
    return x + w / 2, y + h

def path(d, theme):
    return (f'<path d="{d}" fill="none" stroke="{theme["muted"]}" stroke-opacity=".70" '
            'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#arrow)"/>')

def horizontal(a, b, theme):
    x, y = center_right(a)
    ex, ey = center_left(b)
    if abs(y - ey) < .01:
        return path(f'M{x+3:g} {y:g} H{ex-6:g}', theme)
    mid = (x + ex) / 2
    return path(f'M{x+3:g} {y:g} H{mid:g} V{ey:g} H{ex-6:g}', theme)

def connectors(scene, boxes, theme):
    layout = scene["layout"]
    pieces = []
    if layout == "flow":
        for a, b in zip(boxes, boxes[1:]):
            pieces.append(horizontal(a, b, theme))
    elif layout == "split":
        for child in boxes[1:]:
            pieces.append(horizontal(boxes[0], child, theme))
    elif layout == "hub":
        sx, sy = bottom(boxes[0])
        for child in boxes[1:]:
            ex, ey = top(child)
            middle = (sy + ey) / 2
            pieces.append(path(f'M{sx:g} {sy+3:g} V{middle:g} H{ex:g} V{ey-6:g}', theme))
    elif layout == "timeline":
        pieces.append(horizontal(boxes[0], boxes[1], theme))
        pieces.append(horizontal(boxes[1], boxes[2], theme))
        sx, sy = bottom(boxes[0])
        ex, ey = center_left(boxes[3])
        pieces.append(path(f'M{sx:g} {sy+3:g} V{ey:g} H{ex-6:g}', theme))
        sx, sy = center_right(boxes[3])
        ex, ey = bottom(boxes[2])
        pieces.append(path(f'M{sx+3:g} {sy:g} H{ex:g} V{ey+6:g}', theme))
    by_id = {node["id"]: box for node, box in zip(scene["nodes"], boxes)}
    for edge in scene.get("edges", []):
        pieces.append(horizontal(by_id[edge["from"]], by_id[edge["to"]], theme))
    return pieces

def phase_css(n, seconds):
    """Each trace step stays visible for almost its entire interval. Base SVG
    opacity provides a readable first step if animation is unsupported."""
    duration = seconds * n
    rules = []
    for i in range(n):
        start = 100 * i / n
        stop = 100 * (i + 1) / n
        fade = min(1.4, (stop - start) * .12)
        if n == 1:
            frames = "0%,100% {opacity:1}"
        elif i == 0:
            frames = (f"0%,{stop-fade:.3f}%{{opacity:1}} "
                      f"{stop:.3f}%,{100-fade:.3f}%{{opacity:0}} 100%{{opacity:1}}")
        elif i == n - 1:
            frames = (f"0%,{start-fade:.3f}%{{opacity:0}} {start:.3f}%,"
                      f"{100-fade:.3f}%{{opacity:1}} 100%{{opacity:0}}")
        else:
            frames = (f"0%,{start-fade:.3f}%{{opacity:0}} {start:.3f}%,"
                      f"{stop-fade:.3f}%{{opacity:1}} {stop:.3f}%,100%{{opacity:0}}")
        rules.append(f"@keyframes phase{i} {{{frames}}}")
        rules.append(f".phase{i} {{ animation: phase{i} {duration:g}s linear infinite; }}")
    rules.append('@media (prefers-reduced-motion: reduce) { [class^="phase"] { animation: none !important; } }')
    return "\n".join(rules)

def card(node, box, theme, row=False):
    x, y, w, h = box
    accent = theme[node.get("tone", "blue")]
    pieces = [rect(x, y, w, h, fill=theme["panel"], stroke=theme["border"], radius=13)]
    pieces.append(rect(x + 14, y + 15, 4, h - 30, fill=accent, radius=2))
    if row:
        label_width = 186
        value_x = x + 234
        pieces.append(text(x + 28, y + 39, node["label"], accent, fit(node["label"], label_width, 18), 700))
        pieces.append(text(value_x, y + 30, node["value"], theme["text"],
                           fit(node["value"], w - 254, 22, True), 650, mono=True))
        if node.get("note"):
            pieces.append(text(value_x, y + 55, node["note"], theme["muted"],
                               fit(node["note"], w - 254, 16), 400))
    else:
        pieces.append(text(x + 28, y + 31, node["label"], accent,
                           fit(node["label"], w - 47, 16), 700))
        pieces.append(text(x + 28, y + h * .58, node["value"], theme["text"],
                           fit(node["value"], w - 47, 23, True), 650, mono=True))
        if node.get("note"):
            pieces.append(text(x + 28, y + h - 18, node["note"], theme["muted"],
                               fit(node["note"], w - 47, 16, False), 400))
    return pieces

def scene_svg(scene, theme):
    boxes, height = positions(scene)
    nodes = scene["nodes"]
    ids = [node["id"] for node in nodes]
    if len(set(ids)) != len(ids) or not scene["steps"]:
        raise ValueError(f"Invalid node or step configuration for {scene['chapter']}")
    for step in scene["steps"]:
        if not set(step["active"]).issubset(ids):
            raise ValueError(f"Unknown active node in {scene['chapter']}")
    title = scene["title"]
    subtitle = scene["subtitle"]
    description = scene["caption"] + " " + " ".join(step["message"] for step in scene["steps"])
    pieces = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="diagram-title diagram-desc">',
              f'<title id="diagram-title">{safe(title)}</title>',
              f'<desc id="diagram-desc">{safe(description)}</desc>',
              '<defs>',
              f'<marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 8 5 L 0 9 z" fill="{theme["muted"]}"/></marker>',
              '<style>', phase_css(len(scene["steps"]), float(theme.get("step_seconds", 3))), '</style>',
              '</defs>',
              rect(1, 1, WIDTH-2, height-2, fill=theme["background"], stroke=theme["border"], radius=18),
              text(MARGIN, 42, title, theme["text"], fit(title, WIDTH-2*MARGIN, 29), 700),
              text(MARGIN, 72, subtitle, theme["muted"], fit(subtitle, WIDTH-2*MARGIN, 17), 400),
              f'<path d="M{MARGIN} 87 H{WIDTH-MARGIN}" stroke="{theme["border"]}"/>']
    pieces += connectors(scene, boxes, theme)
    for node, box in zip(nodes, boxes):
        pieces += card(node, box, theme, row=scene["layout"] == "rows")
    foot_y = height - 57
    pieces.append(rect(MARGIN, foot_y, WIDTH - 2 * MARGIN, 40, fill=theme["trace_panel"], stroke=theme["border"], radius=9))
    # Every card remains visible even when CSS animations are disabled.
    # The animated overlay shows the current operation, never hides the concept.
    geometry = {node["id"]: (node, box) for node, box in zip(nodes, boxes)}
    for i, step in enumerate(scene["steps"]):
        pieces.append(f'<g class="phase{i}" opacity="{1 if i==0 else 0}">')
        for id_ in step["active"]:
            node, box = geometry[id_]
            x, y, w, h = box
            pieces.append(rect(x-2, y-2, w+4, h+4, fill="none", stroke=theme[node.get("tone","blue")], radius=15, width=2.7))
        pieces.append(text(MARGIN+15, foot_y+25, f"STEP {i+1}/{len(scene['steps'])}", theme["teal"], 13, 800))
        pieces.append(text(MARGIN+104, foot_y+25, step["message"], theme["text"], fit(step["message"], WIDTH-2*MARGIN-122, 16), 500))
        pieces.append("</g>")
    pieces.append("</svg>")
    return "\n".join(pieces)+"\n"

def banner_svg(banner, theme):
    """Visible title at all times, with a gentle animated accent instead of
    hiding the text while a CSS animation loads."""
    title = banner["title"]
    subtitle = banner["subtitle"]
    pieces = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="185" viewBox="0 0 {WIDTH} 185" role="img" aria-labelledby="banner-title banner-desc">',
              f'<title id="banner-title">{safe(title)}</title>',
              f'<desc id="banner-desc">{safe(subtitle)}</desc>',
              f'<defs><linearGradient id="hero" x1="0" x2="1"><stop offset="0%" stop-color="{theme["banner_start"]}"/><stop offset="100%" stop-color="{theme["banner_end"]}"/></linearGradient>',
              '<style>@keyframes slide {0%{transform:translateX(0)} 50%{transform:translateX(120px)} 100%{transform:translateX(0)}} .glide{animation:slide 5s ease-in-out infinite} @media (prefers-reduced-motion: reduce){.glide{animation:none}}</style></defs>',
              rect(1, 1, WIDTH-2, 183, fill=theme["background"], stroke=theme["border"], radius=18),
              f'<path d="M42 30 H165 M42 30 V72 M918 155 H795 M918 155 V113" stroke="{theme["border"]}" stroke-width="1.5" fill="none"/>',
              text(WIDTH/2, 77, title, "url(#hero)", fit(title, 850, 46), 800, anchor="middle"),
              text(WIDTH/2, 113, subtitle, theme["muted"], fit(subtitle, 855, 20), 400, anchor="middle"),
              rect(360, 145, 240, 4, fill=theme["border"], radius=2),
              '<g class="glide"><rect x="360" y="145" width="120" height="4" rx="2" fill="url(#hero)"/></g>',
              '</svg>']
    return "\n".join(pieces)+"\n"

def readme_with_visual(original, scene):
    chapter = scene["chapter"]
    filename = f"{chapter}.svg"
    block = (f"{BEGIN}\n"
             f"![{scene['caption']}](../../assets/diagrams/{filename})\n\n"
             f"**Follow the visual:** {scene['caption']}\n{END}")
    if BEGIN in original or END in original:
        pattern = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
        result, count = pattern.subn(lambda _: block, original)
        if count != 1:
            raise ValueError(f"Invalid visual block in {chapter}/README.md")
        return result
    hook = "## Let's understand it first\n\n"
    if hook not in original:
        raise ValueError(f"Expected introductory section missing in {chapter}/README.md")
    start = original.index(hook) + len(hook)
    mark = original.find("\n\n### ", start)
    if mark < 0:
        raise ValueError(f"Expected theory heading missing in {chapter}/README.md")
    return original[:mark] + "\n\n" + block + original[mark:]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated files or README blocks are out of date; never write.")
    parser.add_argument("--chapter", help="Regenerate/check just this chapter slug, e.g. 07-arrays.")
    args = parser.parse_args()
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    theme = config["theme"]
    fundamentals = trace_visuals.load()
    advanced = trace_visuals.load(ROOT/"tools"/"advanced_visuals.json")
    scenes = config["scenes"]
    actual = {p.parent.name for p in (ROOT/"chapters").glob("*/README.md")}
    configured = [scene["chapter"] for scene in scenes] + list(fundamentals["chapters"]) + list(advanced["chapters"])
    legacy_by_chapter = {scene["chapter"]: scene for scene in scenes}
    if len(set(configured)) != len(configured) or set(configured) != actual:
        raise SystemExit(f"Chapter/config mismatch: missing={sorted(actual-set(configured))}, extra={sorted(set(configured)-actual)}")
    if args.chapter and args.chapter not in configured:
        raise SystemExit(f"Unknown chapter: {args.chapter}")
    if not 2.0 <= float(theme.get("step_seconds", 3)) <= 10.0:
        raise SystemExit("Choose a calm animation step duration between 2 and 10 seconds.")
    changes = []
    outputs = {}
    if not args.chapter:
        outputs[ROOT/"assets"/"banner.svg"] = banner_svg(config["banner"], theme)
    for chapter in sorted(configured):
        if args.chapter and chapter != args.chapter:
            continue
        if chapter in fundamentals["chapters"]:
            readme = ROOT/"chapters"/chapter/"README.md"
            outputs.update(trace_visuals.outputs_for(chapter, fundamentals["chapters"][chapter],
                                                     fundamentals["step_seconds"], readme))
            continue
        if chapter in advanced["chapters"]:
            readme = ROOT/"chapters"/chapter/"README.md"
            outputs.update(trace_visuals.outputs_for(chapter, advanced["chapters"][chapter],
                                                     advanced["step_seconds"], readme))
            continue
        scene = legacy_by_chapter[chapter]
        svg = scene_svg(scene, theme)
        outputs[ROOT/"assets"/"diagrams"/f"{chapter}.svg"] = svg
        readme = ROOT/"chapters"/chapter/"README.md"
        outputs[readme] = readme_with_visual(readme.read_text(encoding="utf-8"), scene)
    chapter_data = {
        chapter: (scenes, config["step_seconds"])
        for config in (fundamentals, advanced)
        for chapter, scenes in config["chapters"].items()
    }
    outputs[ROOT / "docs" / "player.html"] = player.build(chapter_data, outputs)
    for ch, content in player.build_chapter_data(chapter_data, outputs).items():
        outputs[ROOT / "docs" / "data" / f"chapter-{ch}.js"] = content
    for path, content in outputs.items():
        if path.suffix == ".svg":
            ElementTree.fromstring(content)
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            changes.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    if args.check and changes:
        print("Out of date:\n" + "\n".join(changes))
        return 1
    if changes:
        print("Updated:\n" + "\n".join(changes))
    else:
        print("Visuals and README blocks are up to date.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
