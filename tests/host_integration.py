import json
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parents[1]
app = root / "app"


def run(payload: str):
    return subprocess.run([str(app)], input=payload, text=True, capture_output=True, timeout=10)


def run_json(obj):
    result = run(json.dumps(obj))
    assert result.returncode == 0, (result.returncode, result.stderr)
    return json.loads(result.stdout)


valid = json.loads((root / "examples" / "valid.json").read_text())
ok = run_json(valid)
assert ok["ok"] is True
assert ok["error"] == ""
assert ok["order"] == valid["order"]
assert ok["forward_edges"] == len(valid["edges"])
assert ok["backward_edges"] == 0
assert ok["ranking_complete"] is True

invalid = json.loads((root / "examples" / "invalid.json").read_text())
bad = run_json(invalid)
assert bad["ok"] is False
assert bad["error"] == "cycle"
assert bad["backward_edges"] == 1

assert run("0 1 2 1\n").stdout.strip() == "accept"
assert run("1 0 2 1\n").stdout.strip() == "reject"
assert run("{").returncode == 2
assert run("x y z w").returncode == 2

print("host integration: valid ranking, backward edge, legacy contract and malformed cases passed")
