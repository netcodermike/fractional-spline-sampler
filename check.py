from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
print("Sample and invalid input checks passed.")

sample = json.loads((root / "sample.json").read_text(encoding="utf-8"))

def run_case(data, *, error=False, encoding="utf-8"):
    with TemporaryDirectory() as directory:
        fixture = Path(directory) / "case.json"
        if isinstance(data, bytes):
            fixture.write_bytes(data)
        else:
            fixture.write_text(json.dumps(data), encoding=encoding)
        run = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
        if error:
            assert run.returncode == 2, run
            return run.stderr
        assert run.returncode == 0, run.stderr
        return json.loads(run.stdout)


grid = run_case({key: value for key, value in sample.items() if key != "parameters"} | {"sampleCount": 5})
assert [row["t"] for row in grid["samples"]] == [0, .25, .5, .75, 1]
assert grid["samples"][2]["point"] == [2, 2]
extreme = sys.float_info.max
constant = run_case({"degree": 1, "points": [[extreme], [extreme]], "knots": [0, 0, 1, 1], "parameters": [.051]})
assert constant["samples"][0]["point"] == [extreme]
from math import nextafter
upper = nextafter(1, 2)
assert "too narrow" in run_case({"degree": 1, "points": [[0], [1]], "knots": [1, 1, upper, upper], "sampleCount": 3}, error=True)
print("Review regression checks passed.")
