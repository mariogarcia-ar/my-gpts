"""Import a prompt or adapt an existing GPT without deleting content."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import gptlib
import new_gpt
from gptlib import GptError

INSTRUCTION_NAMES = ("instructions.md", "SKILL.md", "prompt.md", "prompt.txt", "system.md")
README_NAMES = ("README.md",)
TESTS_NAMES = ("tests.md",)
KNOWLEDGE_DIRS = ("knowledge", "references")
IGNORED = {"evals", "__pycache__", ".git", "results", "scripts"}


def write_target(path: Path, content: str):
    """Write only when the target is absent, empty, or still scaffolded."""
    if path.exists():
        text = path.read_text(encoding="utf-8", errors="replace")
        if text.strip() and not gptlib.is_scaffold(path):
            return "skipped"
        path.write_text(content, encoding="utf-8")
        return "replaced"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "wrote"


def copy_file(source: Path, target: Path, log) -> None:
    try:
        content = source.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        log("skip", f"{gptlib.relative(source)} is not UTF-8 text")
        return
    log(write_target(target, content), gptlib.relative(target))


def import_file(source: Path, folder: Path, log) -> None:
    instructions = folder / "instructions.md"
    if not instructions.exists() or gptlib.is_scaffold(instructions) or not instructions.read_text(
        encoding="utf-8", errors="replace"
    ).strip():
        copy_file(source, instructions, log)
        return
    target = folder / "knowledge" / f"imported-{source.stem}.md"
    copy_file(source, target, log)


def import_dir(source: Path, folder: Path, log) -> None:
    for name in INSTRUCTION_NAMES:
        candidate = source / name
        if candidate.is_file():
            copy_file(candidate, folder / "instructions.md", log)
            break

    for name in README_NAMES:
        if (source / name).is_file():
            copy_file(source / name, folder / "README.md", log)

    for name in TESTS_NAMES:
        if (source / name).is_file():
            copy_file(source / name, folder / "tests.md", log)

    for name in KNOWLEDGE_DIRS:
        base = source / name
        if not base.is_dir():
            continue
        for item in sorted(base.rglob("*")):
            if not item.is_file():
                continue
            copy_file(item, folder / "knowledge" / item.relative_to(base), log)

    for item in sorted(source.iterdir()):
        if item.name in IGNORED or item.name in INSTRUCTION_NAMES + README_NAMES + TESTS_NAMES + KNOWLEDGE_DIRS:
            continue
        if item.is_dir():
            for nested in sorted(item.rglob("*")):
                if nested.is_file():
                    copy_file(nested, folder / "knowledge" / "imported" / item.name / nested.relative_to(item), log)
        elif item.is_file():
            copy_file(item, folder / "knowledge" / "imported" / item.name, log)


def record_origin(folder: Path, source: Path, origin: str, license_: str) -> None:
    readme = folder / "README.md"
    if not readme.is_file():
        return
    text = readme.read_text(encoding="utf-8")
    line = f"- Imported from `{origin or gptlib.relative(source)}` on {gptlib.now():%Y-%m-%d} (license: {license_})"
    if line in text:
        return
    lines = text.splitlines()
    if "## Origins" in lines:
        start = lines.index("## Origins")
        end = start + 1
        while end < len(lines) and not lines[end].startswith("## "):
            end += 1
        while end > start + 1 and not lines[end - 1].strip():
            end -= 1
        lines.insert(end, line)
    else:
        lines += ["", "## Origins", "", line]
    readme.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="prompt file or existing GPT folder to import")
    parser.add_argument("name", help="GPT name: lowercase letters, digits, and hyphens")
    parser.add_argument("-d", "--description", required=True, help="what it does and when to use it")
    parser.add_argument("--origin", default="", help="URL or path to record as the origin")
    parser.add_argument("--license", default="unknown", help="license of the source material")
    args = parser.parse_args(argv)

    if not args.source.exists():
        print(f"error: source not found: {args.source}", file=sys.stderr)
        return 1
    if not gptlib.NAME_RE.match(args.name):
        print(f"error: '{args.name}' is not a valid name; use lowercase letters, digits, and hyphens", file=sys.stderr)
        return 2

    same = gptlib.find_gpts(args.name)
    if same and args.source.resolve() == same[0].resolve():
        print("error: the source is the target GPT; nothing to import", file=sys.stderr)
        return 1

    try:
        existing = gptlib.find_gpts(args.name)
        if existing:
            folder = gptlib.resolve(args.name)
            print(f"target: {gptlib.relative(folder)} (existing)")
        else:
            folder = new_gpt.scaffold(args.name, args.description, args.origin, args.license)
            print(f"target: {gptlib.relative(folder)} (created)")
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    written = []

    def log(action: str, target: str) -> None:
        if action in ("wrote", "replaced"):
            written.append(target)
        print(f"  {action:<8} {target}")

    if args.source.is_file():
        import_file(args.source, folder, log)
    else:
        import_dir(args.source, folder, log)

    record_origin(folder, args.source, args.origin, args.license)

    if not written:
        print("nothing imported: every target already had content", file=sys.stderr)
        return 1

    gptlib.append_journal(
        folder,
        "imported material",
        [
            ("Did", f"imported {len(written)} file(s) from `{args.origin or gptlib.relative(args.source)}`."),
            ("Why", "brought existing material into the collection."),
            ("Next", "complete the license and the cases, then run scripts/validate.py."),
        ],
    )
    print(f"{len(written)} file(s) written; nothing was deleted")
    print("next: complete the license and the cases, then run scripts/validate.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
