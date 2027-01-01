# Visuals: edit and regenerate

Every chapter has two self-contained SVG execution walkthroughs, one for each bundled example. The code statement, movement, values and console output share a single local animation timeline. No GIF exports, external image service, JavaScript or additional Python packages are required.

## Make a change

| Configuration | What it controls |
| :--- | :--- |
| [fundamentals_visuals.json](fundamentals_visuals.json) | Chapters 01–08 and the shared trace colour palette |
| [advanced_visuals.json](advanced_visuals.json) | Chapters 09–24 |
| [course_visuals.json](course_visuals.json) | The main course banner |

Find the chapter using its folder name, for example `07-arrays` or `21-queues-deques`. Edit the scene, then run the generator from the repository root.

```bash
python3 tools/generate_visuals.py
```

To update just one chapter:

```bash
python3 tools/generate_visuals.py --chapter 21-queues-deques
```

Check whether all generated files and README blocks are current without changing them:

```bash
python3 tools/generate_visuals.py --check
```

## Scene configuration

Each chapter has two scenes, defined by these fields:

| Field | Purpose |
| :--- | :--- |
| `source` | Actual Java example filename |
| `title`, `subtitle`, `caption` | Heading, context and permanent lesson takeaway |
| `items` | Named visual objects: indexed cells, variables, decisions, labels or frames. Positions are relative to the 900 × 242 work area. |
| `steps` | Active statement, explanatory sentence (`say`), stored values (`set`), visible/hidden items (`show`/`hide`), console output and movement |
| `code` | An exact Java source statement, ignoring indentation; the generator finds its line number. |
| `line` | Optional explicit source line number for repeated identical statements |
| `source_file` | Optional alternate Java example file relative to the chapter's examples directory |
| `move` | One moving token, with `text`, `from` and `to` (item IDs or coordinate pairs) |
| `moves` | Multiple tokens moving together, useful for insertions, removals and reorder operations. Each may have a `via` coordinate for a segmented route. |
| `settle` | Additional changed item IDs that update when movement finishes (for example, list size). |
| `pointer` | Two item IDs or coordinate pairs for a moving traversal pointer |
| `edges` | Links between items; an individual step can update the current links (for example, reference reassignment or node insertion). |
| `step_seconds`, `seconds` | Overall pace and optional per-step override |

Keep labels short and match the animation to the Java example. A node ID must be unique within a scene. Use `set` to describe changed values, and moving tokens to visualize how those values enter a destination. List order, key-value associations and object references are logical teaching models, not literal JVM memory addresses or internal storage layouts. Thread animations illustrate a possible interleaving; the actual scheduler may choose another.

## Where the changes go

- `assets/banner.svg` — the course banner.
- `assets/diagrams/<chapter>.svg` — first example walkthrough.
- `assets/diagrams/<chapter>-example-2.svg` — second example walkthrough.
- `chapters/<chapter>/README.md` — two small generated diagram-and-caption blocks.

Keep the `course-visual:start/end` and `course-visual-example-2:start/end` comments intact. The generator replaces only these visual blocks; the teaching paragraphs, exercises, Java files and output examples remain independently editable.

## Reading and accessibility

The SVGs use CSS animation inside the image. They repeat automatically in supporting browsers, and keep a readable final state when animations are unavailable or reduced motion is requested. Open an SVG directly in a browser for a larger view. GitHub README images do not provide interactive execution controls.

After editing, run the visual checker and [verify the example programs](README.md). Commit the configuration, generated SVGs and README blocks together.

## Offline player

Edit the question in the scene JSON and playback controls in `tools/player.html`. The generator uses `tools/player.py` to build the example index in `docs/player.html` and the bundles in `docs/data/`. The player loads the selected chapter and works offline when opened from the extracted course folder. Regenerate after changing a scene or template. Use Next to inspect a settled step and Replay step to see its movement once. A URL fragment such as `#ClassMarks` opens that example. Keep the player and data directory together. Run a full generation before a chapter-only update when starting without generated assets.


Use `console` for the compact diagram's latest lines. Add a `stdout` snapshot when that diagram shortens the output or includes echoed keyboard input. Use `stdin` on the step where a learner would type a value. The generator checks each example's final recorded output against the manifest.

The **Run Locally** block uses the files and entry class from the manifest. Keep all needed companion sources in the example's manifest entry.
