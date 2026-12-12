"""Shared helpers for the my-gpts lifecycle tools."""
from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GPTS = ROOT / "gpts"
STATES = ("draft", "beta", "stable")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

# A freshly generated file carries this marker. Tools may replace a marked file
# because it holds no authored content yet.
SCAFFOLD = "<!-- scaffold -->"

SKIP_DIRS = {".git", "__pycache__", "dist", "node_modules", ".venv", "venv"}
TEXT_LIMIT = 2_000_000

SECRET_PATTERNS = (
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Private key", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    (
        "Credential assignment",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|password)\b"
            r"\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"
        ),
    ),
)


class GptError(Exception):
    """A user-facing failure."""


def now() -> dt.datetime:
    return dt.datetime.now().astimezone()


def gpt_dirs():
    return sorted(p for p in GPTS.glob("*/*") if p.is_dir())


def state_of(path: Path) -> str:
    return path.parent.name


def find_gpts(name: str):
    return [p for p in gpt_dirs() if p.name == name]


def resolve(name: str) -> Path:
    matches = find_gpts(name)
    if not matches:
        known = ", ".join(sorted({p.name for p in gpt_dirs()})) or "none"
        raise GptError(f"no GPT named {name!r} under gpts/ (found: {known})")
    if len(matches) > 1:
        where = ", ".join(str(p.relative_to(ROOT)) for p in matches)
        raise GptError(f"GPT {name!r} exists in more than one state: {where}")
    return matches[0]


def relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


@dataclass
class Case:
    number: int
    title: str
    input: str = ""
    expected: str = ""
    contains: list = field(default_factory=list)
    not_contains: list = field(default_factory=list)
    source: str = "tests.md"

    @property
    def assertions(self) -> int:
        return len(self.contains) + len(self.not_contains)


KEY_ALIASES = {
    "input": "input",
    "prompt": "input",
    "expected": "expected",
    "expected result": "expected",
    "contains": "contains",
    "must contain": "contains",
    "contiene": "contains",
    "does not contain": "not_contains",
    "must not contain": "not_contains",
    "no contiene": "not_contains",
}
_KEY_RE = re.compile(
    r"^\s*(" + "|".join(sorted(KEY_ALIASES, key=len, reverse=True)) + r")\s*:\s*(.*)$",
    re.I,
)
_HEADING_RE = re.compile(r"^##\s+(?!#)(.+?)\s*$")


def _add(case: Case, key: str, value: str) -> None:
    value = value.strip()
    if key in ("contains", "not_contains"):
        parts = [p.strip() for p in value.split("|")]
        target = case.contains if key == "contains" else case.not_contains
        target.extend(p for p in parts if p)
        return
    current = getattr(case, key)
    setattr(case, key, f"{current}\n{value}".strip() if current else value)


def parse_tests_md(text: str):
    cases = []
    current = None
    key = None
    for raw in text.splitlines():
        line = raw.rstrip()
        heading = _HEADING_RE.match(line)
        if heading:
            current = Case(number=len(cases) + 1, title=heading.group(1))
            cases.append(current)
            key = None
            continue
        if current is None:
            continue
        match = _KEY_RE.match(line)
        if match:
            key = KEY_ALIASES[match.group(1).strip().lower()]
            if match.group(2).strip():
                _add(current, key, match.group(2))
            continue
        if key and line.strip():
            _add(current, key, line.strip().lstrip("-*").strip())
    return cases


def parse_evals_json(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("evals", []) if isinstance(data, dict) else data
    cases = []
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            continue
        cases.append(
            Case(
                number=index,
                title=str(item.get("id", index)),
                input=str(item.get("prompt", "")),
                expected=str(item.get("expected_output", "")),
                source="evals/evals.json",
            )
        )
    return cases


def load_cases(gpt_dir: Path):
    """Return (cases, source name) for the GPT, or ([], None) when it has none."""
    md = gpt_dir / "tests.md"
    if md.is_file():
        return parse_tests_md(md.read_text(encoding="utf-8")), "tests.md"
    js = gpt_dir / "evals" / "evals.json"
    if js.is_file():
        try:
            return parse_evals_json(js), "evals/evals.json"
        except (ValueError, OSError):
            return [], "evals/evals.json"
    return [], None


def is_scaffold(path: Path) -> bool:
    try:
        return SCAFFOLD in path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return False


def move_gpt(src: Path, dest_state: str) -> Path:
    if dest_state not in STATES:
        raise GptError(f"unknown state {dest_state!r}; use one of {', '.join(STATES)}")
    dest = GPTS / dest_state / src.name
    if dest.exists():
        raise GptError(f"destination already exists: {relative(dest)}")
    dest.parent.mkdir(parents=True, exist_ok=True)

    rel_src, rel_dest = relative(src), relative(dest)
    tracked = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "--", rel_src],
        capture_output=True,
        text=True,
    )
    if tracked.returncode == 0 and tracked.stdout.strip():
        moved = subprocess.run(
            ["git", "-C", str(ROOT), "mv", rel_src, rel_dest],
            capture_output=True,
            text=True,
        )
        if moved.returncode != 0:
            raise GptError(f"git mv failed: {moved.stderr.strip()}")
        return dest

    shutil.move(str(src), str(dest))
    return dest


def text_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            if path.stat().st_size > TEXT_LIMIT:
                continue
            data = path.read_bytes()
        except OSError:
            continue
        if b"\x00" in data[:1024]:
            continue
        try:
            yield path, data.decode("utf-8")
        except UnicodeDecodeError:
            continue


def find_secrets(text: str):
    found = []
    for label, pattern in SECRET_PATTERNS:
        for match in pattern.finditer(text):
            snippet = match.group(0)
            if len(snippet) > 24:
                snippet = snippet[:10] + "..." + snippet[-4:]
            found.append((label, snippet))
    return found


def parse_date(value: str):
    value = value.strip().strip("`")
    for candidate in (value, value[:19], value[:10]):
        for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                parsed = dt.datetime.strptime(candidate, fmt)
            except ValueError:
                continue
            return parsed if parsed.tzinfo else parsed.astimezone()
    return None


def one_line(text: str, limit: int = 120) -> str:
    flat = " ".join(text.split())
    if len(flat) > limit:
        flat = flat[: limit - 1] + "..."
    return flat.replace("|", "\\|")
