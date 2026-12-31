"""Bundle the generated diagrams and readable step summaries for offline playback."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _lessons(chapters, outputs):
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
            source_path = ROOT / "chapters" / chapter / "examples" / scene["source"]
            source_text = source_path.read_text(encoding="utf-8")
            source_lines = source_text.splitlines()
            for step in scene["steps"]:
                seconds = step.get("seconds", default_seconds)
                moving = step.get("move") or step.get("moves")
                delay = min(1.05, seconds * .43) if moving else 0
                elapsed += seconds
                ends.append(elapsed)
                console = step.get("console", console)
                changes = [f"{items[key]['label']} → {value}" for key, value in step.get("set", {}).items()]
                values.update(step.get("set", {}))
                visible.update(step.get("show", []))
                visible.difference_update(step.get("hide", []))
                state = [f"{item['label']} · {values[key]}" for key, item in items.items()
                         if key in visible and values[key] not in ("", "—", None)]
                line_no = None
                if "code" in step and not step.get("source_file"):
                    matches = [idx for idx, ln in enumerate(source_lines, 1) if ln.strip() == step["code"]]
                    if matches:
                        line_no = step.get("line", matches[0])
                lines.append([step.get("command") or step.get("code"), step["say"],
                              "  ·  ".join(changes), console if isinstance(console, str) else "\n".join(console), delay * 1000, state, line_no])
            ends[-1] += 2.5
            name = Path(scene["source"]).stem
            needs_stdin = "System.in" in source_text or "Scanner" in source_text
            companion_files = sorted({s["source_file"] for s in scene["steps"] if s.get("source_file")})
            needs_companion = bool(companion_files)
            cmds = [s["command"] for s in scene["steps"] if s.get("command")]
            sources = [f"examples/{scene['source']}"] + [f"examples/{cf}" for cf in companion_files]
            local_cmd = f"cd chapters/{chapter}\n" + (
                "\n".join(cmds) if cmds else f"javac -d out {' '.join(sources)}\njava -cp out {name}"
            )
            if needs_stdin:
                meta = {"runOnline": False, "reason": "Needs keyboard input (Scanner)", "localCmd": local_cmd}
            elif needs_companion:
                meta = {"runOnline": False, "reason": "Uses a companion package file", "localCmd": local_cmd}
            else:
                meta = {"runOnline": True, "reason": "", "localCmd": local_cmd}
            lessons.append([chapter[:2] + " / " + name + " • " + scene["title"], svg,
                            [100 * end / ends[-1] for end in ends], lines, chapter, name, scene["question"], source_text, meta])
    return lessons


def build(chapters, outputs):
    lessons = _lessons(chapters, outputs)
    template = (ROOT / "tools" / "player.html").read_text(encoding="utf-8")
    return template.replace("DATA", json.dumps(lessons).replace("</", "<\\/"))


def build_chapter_data(chapters, outputs):
    grouped = {}
    for item in _lessons(chapters, outputs):
        ch = item[4][:2]
        grouped.setdefault(ch, {})[item[5]] = item
    return {
        ch: "window.COURSE_ANIMATIONS=" + json.dumps(items).replace("</", "<\\/") + ";\n"
        for ch, items in sorted(grouped.items())
    }
