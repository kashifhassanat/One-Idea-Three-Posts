"""Score the saved n8n captions with the same shop checklist as the Python app."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from evaluate import CONCEPTS, PLATFORMS, checklist


def main():
    runs = json.loads((HERE / "evaluation/runs.json").read_text(encoding="utf-8"))
    ideas = json.loads((HERE.parent / "ideas.json").read_text(encoding="utf-8"))
    if [run["idea"] for run in runs] != ideas or len(ideas) != len(CONCEPTS):
        raise ValueError("The saved runs must match the ten evaluation ideas in order.")
    voice = (HERE.parent / "prompts/voice.md").read_text(encoding="utf-8")
    banned = next(line.split(": ", 1)[1].split(" | ") for line in voice.splitlines()
                  if line.startswith("Avoid these phrases:"))
    rows = []
    for run, concepts in zip(runs, CONCEPTS):
        for platform in PLATFORMS:
            caption = run["pack"][platform]
            checks = checklist(platform, caption, concepts, banned)
            rows.append({"idea_id": run["id"], "platform": platform, "characters": len(caption),
                         **checks, "pass": all(checks.values())})
    with (HERE / "evaluation/scores.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    passed = sum(row["pass"] for row in rows)
    print(f"{passed}/{len(rows)} drafts passed ({passed / len(rows):.0%}).")


if __name__ == "__main__":
    main()
