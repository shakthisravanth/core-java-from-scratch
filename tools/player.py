"""Bundle the generated diagrams and readable step summaries for offline playback."""
import json
import shlex
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def example_commands(chapter, case):
    """Generate a terminal block from the same source list the verifier runs."""
    folder = Path("chapters") / chapter
    files = [Path(file).relative_to(folder).as_posix() for file in case["files"]]
    return "\n".join((
        f"cd {shlex.quote(folder.as_posix())}",
        shlex.join(["javac", "-d", "out", *files]),
        shlex.join(["java", "-cp", "out", case["main"]]),
    ))


def _lessons(chapters, outputs):
    cases = {case["files"][0]: case for case in
             json.loads((ROOT / "tools" / "manifest.json").read_text(encoding="utf-8"))
             if case["name"] == case["main"]}
    lessons = []
    for chapter, (scenes, default_seconds) in sorted(chapters.items()):
        for index, scene in enumerate(scenes):
            suffix = "-example-2" if index else ""
            path = ROOT / "assets" / "diagrams" / f"{chapter}{suffix}.svg"
            svg = outputs.get(path) or path.read_text(encoding="utf-8")
            # Playback is paused until requested, including in reduced-motion mode.
            svg = svg.replace("@media (prefers-reduced-motion: reduce) { g {animation:none!important} }", "")
            elapsed = 0
            ends = []
            lines = []
            items = {item["id"]: item for item in scene["items"]}
            values = {key: item.get("value", "") for key, item in items.items()}
            visible = {key for key, item in items.items() if not item.get("hidden")}
            console = []
            typed_input = []
            primary = scene["source"]
            folder = ROOT / "chapters" / chapter
            case = cases[(folder / "examples" / primary).relative_to(ROOT).as_posix()]
            sources = {
                Path(file).relative_to(Path("chapters") / chapter / "examples").as_posix():
                    (ROOT / file).read_text(encoding="utf-8")
                for file in case["files"]
            }
            source_lines = {name: source.splitlines() for name, source in sources.items()}
            for step in scene["steps"]:
                seconds = step.get("seconds", default_seconds)
                moving = step.get("move") or step.get("moves")
                delay = min(1.05, seconds * .43) if moving else 0
                elapsed += seconds
                ends.append(elapsed)
                console = step.get("stdout", step.get("console", console))
                if "stdin" in step:
                    typed_input.append(step["stdin"])
                changed = step.get("set", {})
                labels = [items[key].get("state_label", items[key]["label"]) for key in changed]
                changes = [f"{label} → {value}" for label, value in zip(labels, changed.values())]
                values.update(step.get("set", {}))
                visible.update(step.get("show", []))
                visible.difference_update(step.get("hide", []))
                state = [f"{item.get('state_label', item['label'])} · {values[key]}" for key, item in items.items()
                         if key in visible and values[key] not in ("", "—", None)]
                source_file = step.get("source_file", primary)
                line_no = None
                if "code" in step:
                    matches = [idx for idx, line in enumerate(source_lines[source_file], 1)
                               if line.strip() == step["code"]]
                    line_no = step.get("line", matches[0])
                lines.append([
                    step.get("command") or step.get("code"), step["say"], "  ·  ".join(changes),
                    console if isinstance(console, str) else "\n".join(console),
                    delay * 1000, state, line_no, source_file, "\n".join(typed_input), labels,
                ])
            ends[-1] += 2.5
            name = Path(primary).stem
            if lines[-1][3].strip() != case["expected"].strip():
                raise ValueError(f"{name}: final player output must match the manifest")
            meta = {"localCmd": example_commands(chapter, case), "sources": sources}
            lessons.append([
                chapter[:2] + " / " + name + " • " + scene["title"], svg,
                [100 * end / ends[-1] for end in ends], lines, chapter, name,
                scene["question"], sources[primary], meta,
            ])
    return lessons


def build(chapters, outputs):
    examples = [[item[0], item[4][:2], item[5]] for item in _lessons(chapters, outputs)]
    template = (ROOT / "tools" / "player.html").read_text(encoding="utf-8")
    return template.replace("DATA", json.dumps(examples, separators=(",", ":")).replace("</", "<\\/"), 1)


def build_chapter_data(chapters, outputs):
    grouped = {}
    for item in _lessons(chapters, outputs):
        ch = item[4][:2]
        grouped.setdefault(ch, {})[item[5]] = item
    return {
        ch: "window.COURSE_ANIMATIONS=" + json.dumps(items, separators=(",", ":")).replace("</", "<\\/") + ";\n"
        for ch, items in sorted(grouped.items())
    }
