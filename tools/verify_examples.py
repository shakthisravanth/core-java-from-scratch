import concurrent.futures
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cases = json.loads((ROOT / "tools" / "manifest.json").read_text())
if not shutil.which("java"):
    raise SystemExit("Install a JDK and ensure java is available on PATH.")

javac = ["javac"] if shutil.which("javac") else ["java", "-m", "jdk.compiler/com.sun.tools.javac.Main"]
version = subprocess.run(javac + ["-version"], capture_output=True, text=True)
if version.returncode:
    raise SystemExit("Compiler not available. Install a JDK.")
java8_flags = ["-source", "8", "-target", "8"]
with tempfile.TemporaryDirectory(prefix="java-course-probe-") as probe:
    source = Path(probe) / "Compatibility.java"
    source.write_text("class Compatibility {}\n")
    release = subprocess.run(javac + ["--release", "8", str(source)], capture_output=True, text=True)
compatibility = java8_flags if release.returncode else ["--release", "8"]
if release.returncode:
    print("Java 8 release symbols unavailable. Checking Java 8 source and bytecode targets against the installed JDK.")


def normalize(text):
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").strip().splitlines())


def verify(case):
    # Build only the files this example advertises. Separate output folders
    # prevent classes from another lesson from satisfying a missing dependency.
    sources = [str(ROOT / file) for file in case["files"]]
    with tempfile.TemporaryDirectory(prefix="java-course-") as out:
        try:
            compiled = subprocess.run(javac + compatibility + ["-d", out] + sources,
                                      cwd=out, capture_output=True, text=True, timeout=30)
            if compiled.returncode:
                return case["name"], False, "Compilation failed: " + compiled.stderr
            result = subprocess.run(["java", "-cp", out, case["main"]],
                                    cwd=out, input=case["input"],
                                    capture_output=True, text=True, timeout=15)
            passed = result.returncode == 0 and normalize(result.stdout) == normalize(case["expected"])
            detail = "" if passed else repr(result.stdout) + " expected " + repr(case["expected"]) + " stderr " + result.stderr
            return case["name"], passed, detail
        except subprocess.TimeoutExpired as exc:
            return case["name"], False, f"{exc.cmd[0]} timed out"


with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(verify, cases))
for name, passed, detail in results:
    print(("PASS" if passed else "FAIL") + " " + name + (" | " + detail if detail else ""))
passed = sum(ok for _, ok, _ in results)
print("Passed:", passed, "/", len(cases))
if passed != len(cases):
    raise SystemExit(1)
