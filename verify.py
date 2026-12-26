"""Build, validate the eleven Lean axiom reports and run independent checks."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent


def main():
    subprocess.run(["lake", "build"], cwd=root, check=True)
    result = subprocess.run(["lake", "env", "lean", "-DwarningAsError=true",
                             "Certificate.lean"], cwd=root, encoding="utf-8",
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(result.stdout, flush=True)
    result.check_returncode()
    expected = {"endpoints"} | {f"range{i}" for i in range(10)}
    reports = set(re.findall(
        r"'DepthProfile\.(\w+)' does not depend on any axioms", result.stdout))
    if reports != expected:
        raise SystemExit(f"Missing or unexpected reports: {reports ^ expected}")
    print("PASS. All eleven certificates are axiom-free.", flush=True)
    subprocess.run([sys.executable, "check.py"], cwd=root, check=True)


if __name__ == "__main__":
    main()
