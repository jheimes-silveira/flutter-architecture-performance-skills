#!/usr/bin/env python3
"""Valida frontmatter mínimo das skills deste repositório."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
for skill in sorted((root / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    match = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: (.+)\n---\n", text)
    if not match:
        errors.append(f"{skill}: frontmatter inválido")
        continue
    if match.group(1) != skill.parent.name:
        errors.append(f"{skill}: name difere da pasta")
    if len(match.group(2)) < 80:
        errors.append(f"{skill}: description curta demais")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Skills válidas.")
