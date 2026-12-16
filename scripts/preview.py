"""Render the synthetic digest without network access or credentials."""
import json
from pathlib import Path


def render(data):
    if data.get("synthetic") is not True:
        raise ValueError("This preview accepts the synthetic fixture only.")
    sources = {item["id"]: item for item in data["sources"]}
    lines = ["# Weekly competitor feedback", "", "Synthetic demonstration only.", ""]
    for theme in data["summary"]["themes"]:
        ids = list(dict.fromkeys(theme["source_ids"]))
        if not ids or any(item not in sources for item in ids):
            raise ValueError("Missing or unknown evidence identifier.")
        lines.extend([
            "## " + theme["product"], "",
            theme["pain_point"], "",
            "Unique example sources: " + str(len(ids)),
            "Evidence: " + ", ".join(ids),
            "Interpretation: " + theme["interpretation"],
            "Research question: " + theme["research_question"],
            "Uncertainty: " + theme["uncertainty"], "",
        ])
    lines.extend(["## Limitations", ""])
    lines.extend("* " + item for item in data["summary"]["limitations"])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    fixture = json.loads((root / "examples" / "feedback.json").read_text())
    print(render(fixture), end="")
