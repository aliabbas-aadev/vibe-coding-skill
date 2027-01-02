from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / "skills" / "vibe-coding-engineering"
manifest = (skill / "SKILL.md").read_text(encoding="utf-8")
match = re.match(r"^---\n(.*?)\n---\n", manifest, re.S)
assert match, "Missing YAML frontmatter"
head = match.group(1)
name = re.search(r"^name: ([a-z0-9-]+)$", head, re.M).group(1)
assert name == skill.name and len(name) <= 64 and "--" not in name
description = re.search(r"^description: (.+)$", head, re.M).group(1)
assert 0 < len(description) <= 1024
checklist = (skill / "references" / "checklist.md").read_text(encoding="utf-8")
ids = [int(i) for i in re.findall(r"^(\d+)\. \*\*", checklist, re.M)]
assert ids == list(range(1, 83)), f"Unexpected controls: {ids}"
assert "21. **Background job queues." in checklist
assert "64. **Resource ownership." in checklist
assert "license: MIT" in manifest
assert (root / "LICENSE").read_text() == (skill / "LICENSE").read_text()
assert "MIT License" in (root / "LICENSE").read_text()
assert "81. **Privacy policy and applicable legal obligations." in checklist
assert "82. **Age assurance and parental or guardian consent." in checklist
assert "version: \"1.2.0\"" in manifest
for link in re.findall(r"\]\(([^)]+)\)", manifest):
    assert (skill / link).is_file(), f"Broken local resource: {link}"
for status in ("Implemented", "Partial", "Pending", "N/A"):
    assert status in manifest and status in (skill / "assets" / "audit-report.md").read_text()
assert "aliabbas-aadev/vibe-coding-skill" in (root / "README.md").read_text()
print("PASS: skill manifest, name, reference paths, 82 unique ordered controls, report statuses, install guide.")
