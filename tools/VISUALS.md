# Visuals: edit and regenerate

The chapter diagrams are short, animated dry runs. Each shows the whole concept, then highlights the current step. They are self-contained SVG files stored in this repository, so the course does not depend on an image service or a collection of GIFs.

## Make a change

1. Open [course_visuals.json](course_visuals.json).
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

## What can I change?

| Configuration | What it controls |
| :--- | :--- |
| `theme` | Colours for every diagram and the banner |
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
- `assets/diagrams/<chapter>.svg` — one walkthrough per chapter.
- `chapters/<chapter>/README.md` — a small generated diagram-and-caption block.

The generator only replaces the content between the `course-visual:start` and `course-visual:end` comments. Keep those markers in each README. The teaching paragraphs, code examples, output blocks, practices and solutions remain independently editable.

If you add a chapter, add its scene to the configuration too. Keep the chapter's introductory section, and the generator will place its visual before the first theory subsection.

## Reading and accessibility

The SVGs use CSS animation inside the image, not JavaScript. All important diagram labels and values stay visible in a static rendering, and the diagrams respect the browser's reduced-motion preference. The same concept is explained in the surrounding chapter text, so the animation is an aid to learning, not a requirement. You can open an SVG in a browser for a larger view.

After editing, run the visual checker and [verify the example programs](README.md).
