"""Refresh the portable skill reference from the manifesto, or check it with --check."""
import argparse
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
target = root / ".agents/skills/delegation/references/principles.md"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()

readme = (root / "README.md").read_text(encoding="utf-8")
start = readme.index("## the principles of delegation\n")
end = readme.index("## six months from now\n", start)
body = readme[start:end].rstrip()
if re.findall(r"^### (\d+)\. ", body, re.MULTILINE) != list("123456789"):
    raise SystemExit("Expected principles 1 to 9 in order. Check README.md.")

reference = (
    "<!-- Generated from README.md by scripts/sync_principles.py -->\n"
    "[The delegation manifesto](https://github.com/Quisharoo/delegation-manifesto)"
    " · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)\n\n"
    + body + "\n"
)
if args.check:
    if not target.exists() or target.read_text(encoding="utf-8") != reference:
        raise SystemExit("Run python3 scripts/sync_principles.py and commit the reference.")
else:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(reference, encoding="utf-8")
