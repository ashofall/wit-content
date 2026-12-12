import json
from pathlib import Path

path = Path("content.json")
data = json.loads(path.read_text())
reserve = json.loads(Path("reserve.json").read_text())

changed = False

for category in ["slang", "humor", "vocab", "charisma"]:
    existing = {
        row[0].strip().casefold()
        for row in data[category]
    }

    for row in reserve[category]:
        if row[0].strip().casefold() not in existing:
            data[category].append(row)
            print("Released:", category, row[0])
            changed = True
            break
    else:
        print("Reserve exhausted:", category)

if changed:
    data["version"] = data.get("version", 1) + 1
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False)
        + "\n",
        encoding="utf-8"
    )
else:
    print("No new content available")
