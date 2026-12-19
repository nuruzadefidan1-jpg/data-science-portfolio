"""Check the portfolio's local structure and Python notebook syntax."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_SECTIONS = (
    "## Introduction",
    "## Objective",
    "## Import Libraries",
    "## Load Dataset",
    "## Initial Dataset Inspection",
    "## Main Analysis",
    "## Data Cleaning or Transformation",
    "## Visualization",
    "## Findings",
    "## Conclusion",
)
README_SECTIONS = (
    "## Project Overview",
    "## Objective",
    "## Dataset Description",
    "## Tools and Libraries",
    "## Step-by-Step Methodology",
    "## Important Python Functions",
    "## Key Findings",
    "## Conclusion",
    "## Dataset Source",
)


def main() -> int:
    errors: list[str] = []
    notebooks = sorted(ROOT.rglob("notebook.ipynb"))
    if len(notebooks) != 20:
        errors.append(f"Expected 20 notebooks; found {len(notebooks)}.")

    for notebook_path in notebooks:
        relative = notebook_path.relative_to(ROOT)
        try:
            notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{relative}: cannot read notebook JSON ({error}).")
            continue

        markdown = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook.get("cells", [])
            if cell.get("cell_type") == "markdown"
        )
        for section in NOTEBOOK_SECTIONS:
            if section not in markdown:
                errors.append(f"{relative}: missing notebook section {section}.")

        code_cells = [cell for cell in notebook.get("cells", []) if cell.get("cell_type") == "code"]
        if not code_cells:
            errors.append(f"{relative}: no Python code cells found.")
        for index, cell in enumerate(code_cells, start=1):
            source = "".join(cell.get("source", []))
            try:
                ast.parse(source, filename=f"{relative}:cell-{index}")
            except SyntaxError as error:
                errors.append(f"{relative}: Python syntax error in code cell {index}: {error}.")

        guide = notebook_path.parent / "README.md"
        if not guide.is_file():
            errors.append(f"{relative}: project README.md is missing.")
        else:
            guide_text = guide.read_text(encoding="utf-8")
            for section in README_SECTIONS:
                if section not in guide_text:
                    errors.append(f"{guide.relative_to(ROOT)}: missing section {section}.")

        chart = notebook_path.parent / "outputs" / "analysis.png"
        if not chart.is_file() or chart.stat().st_size == 0:
            errors.append(f"{relative}: outputs/analysis.png is missing or empty.")

    for name in ("README.md", "requirements.txt", ".gitignore", ".gitattributes"):
        if not (ROOT / name).is_file():
            errors.append(f"Root file {name} is missing.")

    root_readme = ROOT / "README.md"
    if root_readme.is_file():
        text = root_readme.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((?!https?://|mailto:|#)([^)]+)\)", text):
            linked_path = (ROOT / target.split("#", 1)[0]).resolve()
            if not linked_path.exists():
                errors.append(f"README.md: broken local link {target}.")

    if errors:
        print("Portfolio validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Portfolio validation passed: {len(notebooks)} notebooks, project guides, charts, and local README links; Python syntax parses.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
