"""Bundle the generated diagrams and readable step summaries for offline playback."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(chapters, outputs):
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
                lines.append([step.get("command") or step.get("code"), step["say"],
                              "  ·  ".join(changes), console if isinstance(console, str) else "\n".join(console), delay * 1000, state])
            ends[-1] += 2.5
            name = Path(scene["source"]).stem
            lessons.append([chapter[:2] + " / " + name + " • " + scene["title"], svg,
                            [100 * end / ends[-1] for end in ends], lines, chapter, name, scene["question"]])
    template = (ROOT / "tools" / "player.html").read_text(encoding="utf-8")
    return template.replace("DATA", json.dumps(lessons).replace("</", "<\\/"))
