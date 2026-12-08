"""Write the one-shot TypeScript prompt formula entry."""

import os

ENTRY = """Build [APP] for [USERS] that [CORE_JOB]; stack: [STACK]; done means [ACCEPTANCE_TESTS]. Act as a senior TypeScript engineer shipping production code in one pass: list assumptions and a file plan, then implement, asking only if requirements contradict. Non-negotiables: strict tsconfig (strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes); no any, ts-ignore, non-null assertions, or unsafe casts; unknown at every boundary, validated before use; explicit Result-style errors, never swallowed; small pure modules, I/O behind injected adapters, no new dependency without naming why. Test the riskiest logic first, cover branches, and add one end-to-end happy path plus its ugliest failure. Loop until green: typecheck, lint, test, build, then smoke-run the app; fix root causes, never weaken a gate or delete a failing test. Before saying shipped, show commands and outputs, a requirement checklist, changed files, and risks. If a gate cannot run, say so and give me the command."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(ENTRY)


if __name__ == "__main__":
    main()
