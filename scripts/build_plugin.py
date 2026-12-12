"""Package a GPT, or the whole skill kit, as an Agent Plugin under dist/.

Without a name it builds dist/my-gpts-kit from .github/skills and plugin/plugin.json.
With a name it builds dist/<name>/ from the GPT folder, dropping tests, results,
and the README, which are yours and not the installer's.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys

import gptlib
from gptlib import ROOT, GptError

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
IGNORED = (
    "evals",
    "tests.md",
    "results.md",
    "journal.md",
    "regressions.md",
    "README.md",
    "__pycache__",
    "*.pyc",
    ".gitkeep",
)


def readme_description(gpt) -> str:
    readme = gpt / "README.md"
    if not readme.is_file():
        return ""
    for line in readme.read_text(encoding="utf-8", errors="replace").splitlines():
        text = line.strip()
        if not text or text.startswith(("#", ">", "<!--", "-", "*", "|", "```")):
            continue
        return " ".join(text.split())
    return ""


def write_manifest(out, name: str, version: str, description: str) -> None:
    manifest = {"$schema": SCHEMA, "name": name, "version": version}
    if description:
        manifest["description"] = description
    (out / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def build_kit(version: str):
    out = ROOT / "dist" / "my-gpts-kit"
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(
        ROOT / ".github" / "skills",
        out / "skills",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    manifest = json.loads((ROOT / "plugin" / "plugin.json").read_text(encoding="utf-8"))
    if version:
        manifest["version"] = version
    (out / "plugin.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return out


def build_gpt(gpt, version: str, description: str):
    name = gpt.name
    out = ROOT / "dist" / name
    shutil.rmtree(out, ignore_errors=True)
    dest = out / "skills" / name
    dest.parent.mkdir(parents=True)
    shutil.copytree(gpt, dest, ignore=shutil.ignore_patterns(*IGNORED))

    skill_md = dest / "SKILL.md"
    instructions = dest / "instructions.md"
    derived = description or readme_description(gpt)
    if not skill_md.is_file():
        if not instructions.is_file():
            raise GptError("the GPT has neither SKILL.md nor instructions.md to package")
        if not derived:
            raise GptError("cannot derive a description; pass --description")
        body = instructions.read_text(encoding="utf-8").strip()
        skill_md.write_text(
            f"---\nname: {name}\ndescription: {derived}\n---\n{body}\n", encoding="utf-8"
        )
        print("generated SKILL.md from instructions.md and the README description")

    if instructions.is_file():
        instructions.unlink()
        print("dropped instructions.md: the package ships SKILL.md only")

    write_manifest(out, name, version, derived)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("name", nargs="?", help="GPT name; omit to build the skill kit")
    parser.add_argument("--version", default="", help="version for plugin.json (default: 0.1.0 for a GPT)")
    parser.add_argument("--description", default="", help="description for plugin.json and a generated SKILL.md")
    args = parser.parse_args(argv)

    try:
        if args.name:
            out = build_gpt(gptlib.resolve(args.name), args.version or "0.1.0", args.description)
        else:
            out = build_kit(args.version)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(gptlib.relative(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
