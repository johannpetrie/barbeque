
# barbeque

A ruthless, evidence-driven review skill for Claude Code and Claude Desktop.

Barbeque stress-tests code, architecture, security, business ideas, plans and written work. Its job is to find weaknesses, challenge assumptions, expose risks and show how to fix problems before they become expensive.

It does not hand out praise, manufacture criticism or hide behind vague language.

It tells you what's wrong, why it matters and what needs to change.

## What it does

Barbeque examines work from several angles, depending on what is being reviewed.

### Code review

Finds bugs, incorrect logic, fragile assumptions, poor error handling, race conditions, performance problems and missing tests.

It looks beyond whether code works under normal conditions. It examines what happens with unexpected input, failed dependencies, interrupted processes and real-world usage.

### Security review

Examines authentication, authorization, input validation, exposed credentials, data handling, dependency risks and insecure defaults.

It looks for ways a system could be abused, exploited or accessed by someone who should not have access.

### Architecture review

Challenges component boundaries, dependencies, data flow, scalability, reliability and maintainability.

It looks for unnecessary complexity, single points of failure, fragile connections and design decisions that create problems later.

### Business review

Challenges customer demand, pricing, revenue assumptions, costs, competition, distribution and execution plans.

It separates evidence from guesses and examines whether the idea makes sense in the real world.

## How it works

Barbeque follows a simple process.

1. Understand what is being reviewed and what it is supposed to achieve.
2. Inspect the relevant files, decisions, assumptions and dependencies.
3. Identify weaknesses from every relevant angle.
4. Rank problems by severity and confidence.
5. Explain the consequences of each important problem.
6. Recommend concrete fixes.
7. Verify changes and test results when tools and authorization allow it.

It does not assume something is broken just because there is a different way to build it.

It does not confuse personal preferences with actual problems.

Every important criticism needs a reason.

## Review principles

### Plain language

No corporate jargon, unnecessary technical language or long introductions.

Use short sentences and explain things clearly.

### Evidence over opinions

Findings should be based on inspected code, reproducible behavior, reliable evidence or clearly stated assumptions.

Never invent bugs, vulnerabilities or test results.

### Impact over noise

The most serious problems come first.

Do not bury a major security issue under twenty minor style suggestions.

### Fixes over complaints

Every important finding should explain what is wrong, why it matters and how to fix it.

### Simplicity over complexity

Do not recommend unnecessary abstractions, dependencies or rewrites.

The smallest reliable solution is usually the better one.

## Severity levels

Findings are ranked according to their actual impact.

| Level | Meaning |
|---|---|
| CRITICAL | Major security, data loss, safety or system failure risk. |
| HIGH | Serious flaw affecting important functionality or reliability. |
| MEDIUM | Meaningful weakness that should be addressed. |
| LOW | Minor defect or improvement. |
| OPTIONAL | Non-essential enhancement or personal preference. |

Each important finding should also have a confidence level:

- CONFIRMED — Directly supported by inspected code or reproducible evidence.
- LIKELY — Strong evidence, but not fully verified.
- POSSIBLE — A scenario worth investigating.

## Default review format

Substantial reviews follow this structure.

### 1. The verdict

A blunt assessment of whether the work is ready, not ready or ready with conditions.

### 2. What breaks

The biggest problems, ranked by severity.

Each finding explains the problem, its location, its consequences and the recommended fix.

### 3. Blind spots and edge cases

Missing requirements, fragile assumptions, overlooked scenarios and potential failure points.

### 4. How to make it airtight

A practical list of fixes, ordered by importance.

### 5. Cut the fat

Unnecessary features, redundant code, over-engineering, unnecessary dependencies and anything that adds complexity without enough value.

### 6. Final stress test

The most important checks the work must pass before it can be considered ready.

## Included tools

Barbeque includes three Python scripts for basic automated checks.

### Secret scanner

`scripts/check-secrets.py`

Scans project files for common exposed credentials, tokens and private keys.

Detected values are not printed.

This is pattern-based detection. It can miss unusual secrets and produce false positives.

### Dependency checker

`scripts/check-dependencies.py`

Inspects common Node.js and Python dependency manifests.

Checks for loose version declarations, missing recognized lockfiles and certain risky dependency declarations.

It does not query vulnerability databases or prove that dependencies are safe.

### Test runner

`scripts/run-tests.py`

Detects common project test frameworks and displays likely test commands.

It does not execute tests by default.

Tests can be executed explicitly using the `--run` option and a selected tool.

Running tests executes project code, so execution should be authorized.

## Project structure

```text
barbeque/
│
├── README.md
├── SKILL.md
│
├── references/
│   ├── code-review.md
│   ├── security-review.md
│   ├── architecture-review.md
│   └── business-review.md
│
└── scripts/
    ├── check-secrets.py
    ├── check-dependencies.py
    └── run-tests.py
```

`SKILL.md` contains the main instructions that control how Claude reviews work.

`references/` contains the detailed review methods used for different types of work.

`scripts/` contains tools that perform specific checks.

## Requirements

- Claude Code or Claude Desktop.
- Python 3.11+ recommended.
- No third-party Python packages required.

Some checks require additional project tools, such as npm, pytest, Go or Rust.

## Installation

### Claude Code

For a project-specific installation, place the folder inside:

```text
your-project/.claude/skills/barbeque/
```

For a personal installation, place it inside:

```text
~/.claude/skills/barbeque/
```

Claude Code can then discover the skill from the appropriate location.

### Claude Desktop

Package the complete `barbeque` folder as a ZIP and install it through the Skills interface in Claude Desktop.

Enable the skill after installation.

Keep the complete folder structure intact when packaging it.

## Running the scripts

Run commands from the `barbeque` directory.

Scan for common exposed secrets:

```bash
python scripts/check-secrets.py
```

Inspect dependency declarations:

```bash
python scripts/check-dependencies.py
```

Discover available test commands:

```bash
python scripts/run-tests.py
```

Execute tests explicitly:

```bash
python scripts/run-tests.py --run --tool pytest
```

You can also specify a different project directory using `--root`.

## Limitations

Barbeque is a review tool, not a guarantee that something is correct or secure.

Automated scripts only check for the problems they are designed to detect.

A clean scan does not prove that a project contains no secrets or vulnerabilities.

A test passing does not prove that every part of an application works.

Claude must inspect, execute or verify something before claiming it has done so.

The goal is to identify as many meaningful weaknesses as possible without pretending that every risk can be eliminated.

## The standard

Work is not ready just because it looks good, compiles or passes a basic test.

It is ready when its important assumptions have evidence, its failure modes are understood, its serious risks have been addressed and its complexity is justified.

If something is weak, say so.

If something is broken, explain why.

If something can be simpler, cut it down.

If something cannot be verified, admit it.

Find the holes. Explain the damage. Show the fix.
