#!/usr/bin/env python3
"""Fail if any SKILL.md lacks frontmatter `name`/`description` or its name differs from its folder."""
import pathlib, sys

def frontmatter_keys(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    keys = set()
    for line in lines[1:]:
        if line.strip() == "---":
            return keys
        if line and not line[0].isspace() and ":" in line:
            key, _, value = line.partition(":")
            keys.add((key.strip(), value.strip().strip('"\'')))
    return None  # unterminated frontmatter

def errors(root):
    out = []
    for skill in sorted(pathlib.Path(root).glob("plugins/*/skills/*/SKILL.md")):
        keys = frontmatter_keys(skill.read_text(encoding="utf-8"))
        if keys is None:
            out.append(f"{skill}: missing or unterminated frontmatter")
            continue
        fields = dict(keys)
        for required in ("name", "description"):
            if required not in fields:
                out.append(f"{skill}: missing `{required}`")
        if fields.get("name") not in (None, skill.parent.name):
            out.append(f"{skill}: name `{fields['name']}` != folder `{skill.parent.name}`")
    return out

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        assert frontmatter_keys("---\nname: a\ndescription: b\n---\n") == {("name", "a"), ("description", "b")}
        assert frontmatter_keys("no frontmatter") is None
        assert frontmatter_keys("---\nname: a\n") is None
        print("self-test ok")
        sys.exit(0)
    problems = errors(sys.argv[1] if len(sys.argv) > 1 else ".")
    print("\n".join(problems) or "all skills ok")
    sys.exit(1 if problems else 0)
