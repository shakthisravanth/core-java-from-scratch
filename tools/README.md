# Verify the example programs

For instructors and contributors: this repository contains executable Java examples and worked practice solutions. The test script compiles all bundled programs and runs each against its documented input and expected output. It ignores trailing whitespace on printed lines.

Requirements: Python 3 and a JDK with Java 8 or newer. A JDK 17, 21 or 25 is recommended.

From the repository root:

```bash
python3 tools/verify_examples.py
```

The checker uses a temporary output directory, not the source folders. It verifies the examples and the worked solutions; the independent challenges intentionally require learners to implement their own answers.

See [the recorded verification result](TEST_RESULTS.md).

## Maintain the visual walkthroughs

All diagrams and the course banner are generated from one editable configuration. See [Visuals: edit and regenerate](VISUALS.md) for the workflow.
