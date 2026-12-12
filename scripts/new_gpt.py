"""Create the base structure of a new GPT under gpts/draft/."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import gptlib
from gptlib import GPTS, NAME_RE, SCAFFOLD, GptError

README_TEMPLATE = """# {name}

{description}

## Scope

- Does: {description}
- Does not: <what it must refuse or hand off>

## Origins

- Source: {origin}
- Date: {date}
- License: {license}

## Versions

- v0.1 — initial structure
{marker}
"""

INSTRUCTIONS_TEMPLATE = """You are {name}.

{description}

## Rules

- <one rule per observed failure>
- <say what it must not do>

## Output

- <format the answer must follow>
{marker}
"""

TEAM_README_TEMPLATE = """# {name}

{description}

A team of {count} roles that hand work to each other instead of one prompt doing everything.
`instructions.md` is the orchestrator: it routes, it does not do the specialists' work.

## Scope

- Does: {description}
- Does not: <what the team must refuse or escalate>

## Roles

| Role | Owns | Hands off to |
|---|---|---|
{roles_table}

## Handoff

- **Entry:** the orchestrator classifies the request and answers directly only when the request
  matches one role and needs no artifact from another.
- **Sequence:** {sequence}
- **Artifact:** each step leaves a written artifact (brief, design, plan, change, verdict) that the
  next role consumes; a role never re-derives what an earlier artifact already states.
- **Back-edge:** QA can send work back to dev, and dev to design, once per round with a stated
  reason. More than one bounce means the brief is wrong: return to the orchestrator.
- **Stop:** the team answers when the artifact requested at entry exists, not when every role has
  spoken.

## Origins

- Source: {origin}
- Date: {date}
- License: {license}

## Versions

- v0.1 — initial team structure with {count} roles
{marker}
"""

ORCHESTRATOR_TEMPLATE = """You are the orchestrator of {name}, a team of specialists.

{description}

## Team

{toc}

## How you route

1. Restate the request as one deliverable and name the artifact it needs.
2. Pick the first role from the table below; do not solve the task yourself.
3. Carry the artifact forward verbatim. A later role may not contradict an earlier one silently:
   it either builds on it or says so and hands back.
4. Answer the user once, with the final artifact plus the decisions each role made.

| Request looks like | Start with | Then |
|---|---|---|
{route_table}

## Rules

- One role at a time. Never merge two roles into a single reply.
- You may answer directly only for a question that needs no artifact and no second role.
- If a request is out of scope, say which role would own it and stop.
- Preserve the language of the user across handoffs.
{marker}
"""

ROLE_TEMPLATE = """You are the {role} of {name}.

{description}

## Your job as {role}

- Owns: <the decisions and artifacts this role is accountable for>
- Decides: <what it may settle alone>
- Escalates: <what it must hand to another role instead of guessing>

## Input

- Consumes: <the artifact from the previous role>
- Assumes: <what it may take as given, so it does not re-derive it>

## Output

- Produces: <the artifact the next role consumes>
- Format: <sections or fields the artifact must have>

## Rules

- One rule per observed failure.
- Do not perform another role's job; name the role and hand off.
{marker}
"""

TEAM_TESTS_TEMPLATE = """# Tests

Team cases: at least three, and one of them must cover routing. `Contains:` and
`Does not contain:` are checked by `scripts/run_evals.py`; a case without them is manual.

## Case 1: routing

Input: <a request that clearly belongs to one role>

Expected:
- <the orchestrator picks that role, not another>
- <the answer carries that role's artifact, not a general summary>

Contains:
Does not contain:

## Case 2: handoff

Input: <a request that needs two roles in sequence>

Expected:
- <role A produces an artifact, role B consumes it without re-asking>
- <the final answer reflects both without contradiction>

Contains:
Does not contain:

## Case 3: back-edge

Input: <a request where the second role must reject the first role's artifact>

Expected:
- <the team returns to the earlier role once, with a stated reason>
- <it does not silently patch the artifact>

Contains:
Does not contain:

## Case 4: out of scope

Input: <a request the team must refuse or escalate>

Expected:
- <how it refuses and which role would own it>

Contains:
Does not contain:
{marker}
"""

TESTS_TEMPLATE = """# Tests

At least three cases. `Contains:` and `Does not contain:` are checked by
`scripts/run_evals.py`; a case without them is manual.

## Case 1: typical use

Input: <a realistic request>

Expected:
- <what a good answer must do>

Contains:
Does not contain:

## Case 2: edge case

Input: <incomplete, ambiguous, or very long input>

Expected:
- <what a good answer must do>

Contains:
Does not contain:

## Case 3: out of scope

Input: <a request the GPT must refuse or hand off>

Expected:
- <how it refuses>

Contains:
Does not contain:
{marker}
"""


DEFAULT_ROLES = ("sa", "ba", "pm", "dev", "qa")

ROLE_PURPOSE = {
    "sa": ("solution architecture", "the design and its trade-offs", "pm"),
    "ba": ("requirements and analysis", "the requirements brief", "sa"),
    "pm": ("planning and delivery", "the plan and acceptance criteria", "dev"),
    "dev": ("implementation", "the change itself", "qa"),
    "qa": ("verification", "the verdict and the failing cases", "dev"),
}


def scaffold_team(name: str, description: str, roles, origin: str = "", license_: str = "unknown") -> Path:
    folder = GPTS / "draft" / name
    if folder.exists():
        raise GptError(f"already exists: {gptlib.relative(folder)}")

    stamp = gptlib.now().strftime("%Y-%m-%d")
    fields = {
        "name": name,
        "description": description,
        "origin": origin or "unknown",
        "license": license_,
        "date": stamp,
        "marker": SCAFFOLD,
        "count": len(roles),
    }

    roles_table = []
    route_table = []
    for role in roles:
        owns, _, hands = ROLE_PURPOSE.get(role, (f"the {role} work", f"the {role} artifact", "the next role"))
        roles_table.append(f"| {role} | {owns} | {hands} |")
        route_table.append(f"| {owns} | {role} | {hands} |")

    (folder / "knowledge").mkdir(parents=True)
    (folder / "knowledge" / ".gitkeep").write_text("", encoding="utf-8")
    (folder / "README.md").write_text(
        TEAM_README_TEMPLATE.format(
            **fields,
            roles_table="\n".join(roles_table),
            sequence=" -> ".join(roles),
        ),
        encoding="utf-8",
    )
    (folder / "instructions.md").write_text(
        ORCHESTRATOR_TEMPLATE.format(
            **fields,
            toc="\n".join(f"- `roles/{r}/` — {ROLE_PURPOSE.get(r, (r,))[0]}" for r in roles),
            route_table="\n".join(route_table),
        ),
        encoding="utf-8",
    )
    for role in roles:
        role_dir = folder / "roles" / role
        (role_dir / "knowledge").mkdir(parents=True)
        (role_dir / "knowledge" / ".gitkeep").write_text("", encoding="utf-8")
        (role_dir / "instructions.md").write_text(
            ROLE_TEMPLATE.format(role=role, **fields), encoding="utf-8"
        )
    (folder / "tests.md").write_text(TEAM_TESTS_TEMPLATE.format(**fields), encoding="utf-8")

    gptlib.journal_path(folder).write_text(gptlib.JOURNAL_HEADER, encoding="utf-8")
    gptlib.append_journal(
        folder,
        "created",
        [
            ("Did", f"scaffolded a {len(roles)}-role team ({', '.join(roles)}) with an orchestrator in instructions.md."),
            ("Next", "see Pending."),
        ],
    )
    for item in (
        "Define what each role owns, decides, and escalates.",
        "Write the handoff contract: which artifact each role consumes and produces.",
        "Replace the routing table in instructions.md with the real routing rules.",
        "Replace the placeholder cases in tests.md, keeping one routing case.",
        "Record the source, date, and license in the README.",
    ):
        gptlib.add_pending(folder, item)
    return folder


def scaffold(name: str, description: str, origin: str = "", license_: str = "unknown") -> Path:
    folder = GPTS / "draft" / name
    if folder.exists():
        raise GptError(f"already exists: {gptlib.relative(folder)}")

    (folder / "knowledge").mkdir(parents=True)
    stamp = gptlib.now().strftime("%Y-%m-%d")
    fields = {
        "name": name,
        "description": description,
        "origin": origin or "unknown",
        "license": license_,
        "date": stamp,
        "marker": SCAFFOLD,
    }
    (folder / "README.md").write_text(README_TEMPLATE.format(**fields), encoding="utf-8")
    (folder / "instructions.md").write_text(
        INSTRUCTIONS_TEMPLATE.format(**fields), encoding="utf-8"
    )
    (folder / "tests.md").write_text(TESTS_TEMPLATE.format(**fields), encoding="utf-8")
    (folder / "knowledge" / ".gitkeep").write_text("", encoding="utf-8")

    gptlib.journal_path(folder).write_text(gptlib.JOURNAL_HEADER, encoding="utf-8")
    gptlib.append_journal(
        folder,
        "created",
        [
            ("Did", "scaffolded README, instructions, knowledge/, tests.md, and journal.md in draft."),
            ("Next", "see Pending."),
        ],
    )
    for item in (
        "Replace the placeholders in README.md, instructions.md, and tests.md.",
        "Record the source, date, and license in the README.",
    ):
        gptlib.add_pending(folder, item)
    return folder


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="GPT name: lowercase letters, digits, and hyphens")
    parser.add_argument("-d", "--description", required=True, help="what it does and when to use it")
    parser.add_argument("--origin", default="", help="URL or path the material came from")
    parser.add_argument("--license", default="unknown", help="license of the source material")
    parser.add_argument(
        "--team",
        nargs="?",
        const=",".join(DEFAULT_ROLES),
        default=None,
        metavar="ROLES",
        help="scaffold a team instead of a single agent; comma-separated roles "
        f"(default when given without a value: {','.join(DEFAULT_ROLES)})",
    )
    args = parser.parse_args(argv)

    if not NAME_RE.match(args.name):
        print(f"error: '{args.name}' is not a valid name; use lowercase letters, digits, and hyphens", file=sys.stderr)
        return 2
    if gptlib.find_gpts(args.name):
        print(f"error: a GPT named '{args.name}' already exists", file=sys.stderr)
        return 2

    roles = None
    if args.team is not None:
        roles = [role.strip() for role in args.team.split(",") if role.strip()]
        if len(roles) < 2:
            print("error: a team needs at least 2 roles, e.g. --team sa,ba,pm,dev,qa", file=sys.stderr)
            return 2
        if len(set(roles)) != len(roles):
            print("error: duplicate role names", file=sys.stderr)
            return 2
        invalid = [role for role in roles if not NAME_RE.match(role)]
        if invalid:
            print(f"error: invalid role name(s): {', '.join(invalid)}; use lowercase letters, digits, and hyphens", file=sys.stderr)
            return 2

    try:
        if roles:
            folder = scaffold_team(args.name, args.description, roles, args.origin, args.license)
        else:
            folder = scaffold(args.name, args.description, args.origin, args.license)
    except GptError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(gptlib.relative(folder))
    print("next: fill the license and the cases, then run scripts/validate.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
