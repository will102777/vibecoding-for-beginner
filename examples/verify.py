"""Optional dev integration. Install jsonschema 4.26.0 to rerun."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"skills/vibecoding-for-beginner/scripts"))
import vibecore as core


def read(name):
    return json.loads((here/name).read_text(encoding="utf-8"))


schema = read("state.schema.json")
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
s = read("home.json")
validator.validate(s)
for i in range(100):
    args = s, "buttons", f"示例版 {i+2}"
    s = core.apply(*args,core.review(*args)["token"])
    validator.validate(s)
print("101 snapshots valid. Full snapshot vs current JSON (characters):",
      len(core.encode(s)), core.resume(s)["characters"])
s["items"]["buttons"]["version"] = -1
if validator.is_valid(s):
    raise RuntimeError("Invalid revision accepted")
print("Invalid revision rejected")
