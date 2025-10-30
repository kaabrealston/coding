## Repo overview

This repository is a small collection of Python teaching exercises and small projects (units/activities and a turn-based RPG). Files are mostly standalone scripts meant to be run directly with the system Python interpreter. The codebase contains many interactive CLI programs that use input() and print().

Key locations:
- `popo/turn_based_rpg.py` — largest example: modular data dictionaries (CLASSES, MOVES, ITEMS), a Character class, and procedural main loop with interactive menus.
- `unit 1/`, `unit 2/`, `unit 3/`, `activites/` — lesson scripts and short examples. Expect lots of top-level script code and direct calls to functions.

Primary intent for AI edits
- Keep changes minimal and safe: these files are teaching examples. Avoid large refactors that change runtime behavior unless the user asks.
- Prefer adding tests or small helper modules rather than altering interactive flow. If converting interactive programs to importable modules, keep the original script behavior behind `if __name__ == '__main__'`.

How to run and debug
- Run a file directly with Python: `python3 path/to/script.py` (the dev container is Linux).
- Many paths contain spaces (for example `unit 1/`); use quotes in shell commands: `python3 "unit 1/datatypes.py"`.
- Scripts are interactive — when testing non-interactively, stub or mock `input()` or run short smoke-tests that avoid menus.

Project-specific patterns and conventions
- Interactive CLI: Most teaching scripts rely on `input()` for user choices. When editing, maintain prompts exactly (text is used in some simple parsing patterns).
- Data-as-dicts: larger programs (e.g., `turn_based_rpg.py`) define game data as module-level dictionaries (CLASSES, MOVES, ITEMS). Prefer keeping those definitions in the module when making changes so other scripts can import them if needed.
- Minimal object usage: only a few classes (Character). Most exercises are procedural; expect side-effects and global state in scripts.
- Duplicate or odd filenames: look for misspellings and duplicates (example: `activites/9/30/conditionalExercise.py.py`). Be careful when renaming.

Common pitfalls to avoid
- Don't break interactive flows: avoid removing `input()` calls unless converting to a library with tests. If you remove input-based loops, add an alternate non-interactive entrypoint or test harness.
- Watch for hard-coded relative paths and spaces in folder names when running or editing scripts.
- Several files include standalone calls (e.g., `calculate()` at bottom). When turning code into importable functions, move or guard these calls behind `if __name__ == '__main__'`.

Examples to cite in edits
- To add a helper function that can be unit tested, extract logic from `popo/turn_based_rpg.py` (for example: `generate_enemy`, `player_turn`, `enemy_turn`) into small pure functions. Keep I/O (print/input) in thin wrappers.
- When documenting a function, reference the simple teaching style used in `unit 2/functions.py` — short docstrings and examples are preferred.

Testing guidance
- There are no existing test frameworks in the repo. If asked to add tests, prefer `pytest` and add tests that call pure logic (not interactive code). For interactive functions, isolate logic and test the pure functions.

When you're uncertain, ask the repo owner
- Which files should remain untouched as canonical examples? (many are lesson artifacts)
- Are you allowed to rename directories with spaces? The workspace currently uses names like `unit 1` which break many automated tools.

If you edit files:
- Keep changes small and explain why in the PR or commit message.
- Run the modified scripts locally in the dev container and prefer non-destructive edits (add tests or optional wrappers rather than change behavior by default).

Contact points & notes
- This repo appears to be a collection of learning examples rather than a packaged application. Prioritize clarity over deep refactors.

---
If you'd like, I can also:
- Add a lightweight pytest setup and one or two smoke tests for `popo/turn_based_rpg.py` helper functions.
- Normalize filenames (remove accidental duplicate extensions and optionally remove spaces in directory names) behind a user-approved PR.
