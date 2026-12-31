# Visuals: edit and regenerate

The chapter diagrams are short, animated dry runs. The first eight chapters show execution with moving values and changing state; the later chapters highlight conceptual steps. They are self-contained SVG files stored in this repository, so the course does not depend on an image service or a collection of GIFs.

## Make a change

1. Open [fundamentals_visuals.json](fundamentals_visuals.json) for chapters 01–08, or [course_visuals.json](course_visuals.json) for chapters 09–24 and the banner.
2. Find the chapter using its folder name (for example, `07-arrays`).
3. Edit the values, labels, notes or step explanations.
4. Run the generator from the repository root.

```bash
python3 tools/generate_visuals.py
```

To update just one chapter:

```bash
python3 tools/generate_visuals.py --chapter 07-arrays
```

Check that all generated files and README links are current without changing them:

```bash
python3 tools/generate_visuals.py --check
```

Review the generated diff and commit the configuration together with the updated SVGs and README blocks. Python 3 is all the generator needs; no additional packages, video exports or network access are required.

## What can I change in the later-chapter configuration?

| Configuration | What it controls |
| :--- | :--- |
| `theme` | Colours for chapters 09–24 and the banner |
| `theme.step_seconds` | How many seconds each step stays visible (2–10) |
| `banner` | Main course title and subtitle |
| `scenes[].title`, `subtitle` | The chapter diagram heading and context |
| `scenes[].nodes` | Labels, values, notes and accent colours on the cards |
| `scenes[].steps` | Which card IDs are highlighted and what explanation appears |
| `scenes[].caption` | The permanent lesson takeaway below the diagram |
| `scenes[].layout` | The arrangement of the cards |

Choose a layout that explains the concept: `flow` (2–5 connected steps), `array` (2–5 neighbouring cells), `grid` (4 cards), `rows` (2–5 states), `split` (one source and two targets), `hub` (one source and two or three targets), or `timeline` (four cards for main and worker execution).

Keep labels and values short, match each step to the Java example, and use the caption to explain the key idea. A node ID must be unique within that chapter. Every ID listed under a step's `active` field must identify a node in the same scene.

## Where the changes go

- `assets/banner.svg` — the main course banner.
- `assets/diagrams/<chapter>.svg` — one walkthrough for each chapter, with a second example SVG in chapters 01–08.
- `chapters/<chapter>/README.md` — a small generated diagram-and-caption block.

The generator replaces only the marked visual blocks. Keep those markers in each README. The teaching paragraphs, code examples, output blocks, practices and solutions remain independently editable.

If you add a chapter, add its scene to the configuration too. Keep the chapter's introductory section, and the generator will place its visual before the first theory subsection.

## Reading and accessibility

The SVGs use CSS animation inside the image, not JavaScript. All important diagram labels and values stay visible in a static rendering, and the diagrams respect the browser's reduced-motion preference. The same concept is explained in the surrounding chapter text, so the animation is an aid to learning, not a requirement. You can open an SVG in a browser for a larger view.

After editing, run the visual checker and [verify the example programs](README.md).

## Phase 1: execution traces (chapters 01–08)

The first eight chapters now use a more detailed, source-linked trace engine.
There are two SVG walkthroughs per chapter, one for each executable example.
The original diagrams for chapters 09–24 are unchanged.

Edit `tools/fundamentals_visuals.json` for Phase 1. Each chapter has two scenes:
- `source`: the actual Java example filename. A step's `code` must be an
  exact statement (ignoring indentation) in that source; the generator finds its
  line number automatically. A shell command may use `command` instead.
- `items`: named visual objects (indexed cells, variables, decisions, or
  method frames). Positions are relative to the 900 × 242 work area.
- `steps`: active statement, explanatory sentence (`say`), changes to stored
  values (`set`), visible or hidden items (`show`/`hide`), and console output.
- `move`: a token with `text`, `from` and `to`; use item IDs or coordinate pairs.
  The token travels continuously before the destination value is revealed.
- `pointer`: two item IDs or coordinate pairs for the moving traversal pointer.
- `edges`: links between items, optionally routed through coordinate pairs.
- `theme`: colours for the beginner traces.
- `step_seconds`: overall pace; a step can override it using `seconds`.
- `line`: optional source line number for repeated identical statements.

Run the same commands as before, for example:

```bash
python3 tools/generate_visuals.py --chapter 07-arrays
python3 tools/generate_visuals.py --check
```

The generator updates both images and their bounded README blocks. Keep the
`course-visual:start/end` and `course-visual-example-2:start/end` comments.
The old `course_visuals.json` remains the configuration for the later chapters
and banner. The first eight chapters use the new configuration instead.

The visualizations represent logical source-level execution, not literal JVM
object addresses, storage layout or implementation details. Each SVG repeats
its timeline automatically in supporting browsers and keeps the final state
readable if animation is disabled or reduced motion is requested. Open an SVG
directly in a browser for a larger view; GitHub README images do not have
interactive execution controls.
