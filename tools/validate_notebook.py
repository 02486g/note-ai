#!/usr/bin/env python3
"""Validate every notebook in the repo: format, cell syntax, stored outputs.

Run locally before committing; CI runs the same check on every push/PR:
    python3 tools/validate_notebook.py
"""
import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
notebooks = sorted(p for p in ROOT.rglob("*.ipynb") if ".ipynb_checkpoints" not in p.parts)

for nb_path in notebooks:
    rel = nb_path.relative_to(ROOT)
    try:
        nb = json.loads(nb_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"{rel}: cannot read notebook: {e}")
        continue
    if nb.get("nbformat") != 4:
        errors.append(f"{rel}: nbformat must be 4, got {nb.get('nbformat')!r}")
    cells = nb.get("cells") or []
    if not cells:
        errors.append(f"{rel}: notebook has no cells")
    for i, cell in enumerate(cells):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        # Drop IPython magic / shell lines so ast can parse the rest.
        lines = [l for l in src.splitlines() if not l.lstrip().startswith(("!", "%"))]
        try:
            ast.parse("\n".join(lines), filename=f"{rel} cell {i}")
        except SyntaxError as e:
            errors.append(f"{rel} cell {i} syntax error: {e}")
        if cell.get("outputs"):
            errors.append(f"{rel} cell {i} has stored outputs; clear them before committing")

if errors:
    for e in errors:
        print(f"FAIL: {e}")
    sys.exit(1)

print(f"OK: {len(notebooks)} notebook(s) validated")
