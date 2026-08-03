# Contributing

Thank you for contributing to the Autonomous AI Research Laboratory repository. Issue #1 establishes the repository foundation and documentation, so this file describes how to work with the project and how to contribute effectively.

## How to contribute

1. Open an issue using the templates in `.github/ISSUE_TEMPLATE/`.
2. Create a branch using `feature/`, `bugfix/`, or `chore/` prefixes.
3. Use the existing issue and PR templates to describe your work clearly.
4. Keep changes focused and small for review.

## Branch strategy

- `main` - release-ready repository state.
- `feature/*` - new features and enhancements.
- `bugfix/*` - bug fixes and corrective changes.
- `chore/*` - repository maintenance and documentation.

## Pull requests

- Reference the related issue in the PR description.
- Include a summary of changes and how to test them.
- Keep PR scope aligned with a single logical change.
- Use `Reviews` to get feedback before merging.

## Code quality

- Use `ruff` for Python linting.
- Use `black` for Python formatting.
- Use `pytest` for automated tests.
- Use `next lint` for frontend validation.

## Documentation

- Keep `README.md`, `PROJECT.md`, `ROADMAP.md`, `TECH_STACK.md`, and `AGENTS.md` up to date.
- Add new architecture, process, and onboarding documentation under `docs/`.

## Issue and template usage

- Report bugs with `Bug report`.
- Propose improvements with `Feature request`.
- Ask questions with `Question`.
- Track maintenance work with `Chore`.
