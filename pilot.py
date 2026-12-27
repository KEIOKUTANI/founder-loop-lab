"""Check the exploratory pilot separately from the 100 new decisions."""
import json
from pathlib import Path

rows = json.loads(Path(__file__).with_name("pilot.json").read_text())
assert len(rows) == 16
for label, indices in (("Draft", [0]), ("Self", [1]), ("Other", [2, 3])):
    votes = [trios[i] for row in rows for trios in row["trios"].values() for i in indices]
    sensitivity = sum((v[1] == "A") - (v[2] == "A") for v in votes) / len(votes)
    print(label, len(votes), round(100 * sensitivity, 2), "percentage points")
