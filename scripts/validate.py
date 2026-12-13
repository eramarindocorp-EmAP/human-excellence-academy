from pathlib import Path
import json
import sys

root = Path(__file__).resolve().parents[1]
required = ["index.html", "README.md", "docs/architecture-baseline.md",
            "docs/github-native-operating-model.md", "content/curriculum.json"]
missing = [name for name in required if not (root / name).is_file()]
if missing:
    print("Missing required files:", ", ".join(missing))
    sys.exit(1)

html = (root / "index.html").read_text(encoding="utf-8")
if "<!doctype html>" not in html.lower() or "</html>" not in html.lower():
    print("index.html is missing a valid HTML document boundary")
    sys.exit(1)

catalog = json.loads((root / "content/curriculum.json").read_text(encoding="utf-8"))
modules = catalog.get("modules", [])
hours = sum(item.get("hours", 0) for item in modules)
if len(modules) != 10 or hours != 140 or hours != catalog.get("total_learning_hours"):
    print(f"Curriculum validation failed: modules={len(modules)}, hours={hours}")
    sys.exit(1)

print("THEAMS repository validation passed.")
print(f"Validated {len(modules)} curriculum modules / {hours} learning hours.")
