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
is_java8 = "javac 1.8" in version.stdout + version.stderr
compatibility = ["-source", "8", "-target", "8"] if is_java8 else ["--release", "8"]
sources = sorted({str(ROOT / p) for case in cases for p in case["files"]})

def normalize(text):
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").strip().splitlines())

with tempfile.TemporaryDirectory(prefix="java-course-") as out:
    compiled = subprocess.run(javac + compatibility + ["-d", out] + sources,
                              cwd=ROOT, text=True, capture_output=True)
    if compiled.returncode and "release version 8 not supported" in compiled.stderr:
        print("Java 8 release symbols unavailable; checking Java 8 source and bytecode targets against the installed JDK.")
        compiled = subprocess.run(javac + ["-source", "8", "-target", "8", "-d", out] + sources,
                                  cwd=ROOT, text=True, capture_output=True)
    if compiled.returncode:
        print(compiled.stdout)
        print(compiled.stderr)
        raise SystemExit("Compilation failed")

    def verify(case):
        try:
            result = subprocess.run(["java", "-cp", out, case["main"]],
                                    cwd=out, input=case["input"],
                                    capture_output=True, text=True, timeout=15)
            passed = result.returncode == 0 and normalize(result.stdout) == normalize(case["expected"])
            detail = "" if passed else repr(result.stdout) + " expected " + repr(case["expected"]) + " stderr " + result.stderr
            return case["name"], passed, detail
        except subprocess.TimeoutExpired:
            return case["name"], False, "Execution timed out"

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(verify, cases))
    for name, passed, detail in results:
        print(("PASS" if passed else "FAIL") + " " + name + (" | " + detail if detail else ""))
    passed = sum(ok for _, ok, _ in results)
    print("Passed:", passed, "/", len(cases))
    if passed != len(cases):
        raise SystemExit(1)
