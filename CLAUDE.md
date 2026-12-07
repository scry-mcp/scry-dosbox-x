# scry-dosbox-x

Context for a coding assistant working on this repository. The public documentation starts at
`README.md`; this file says what the repository is, how to check a change, and where its rules
live.

## What this repository is

An MCP server that drives a DOS program running in DOSBox-X through the emulator's debugger: it
stops, reads and writes the machine, captures the screen and replays sequences of steps. It is
built on scry-core, the shared package, pinned by a git tag in `pyproject.toml`. The tools'
contracts are in `REFERENCE.md` and `docs/reference/`, generated from the server's registry;
`CONTRIBUTING.md` says where the code lives and how a tool is changed. The sibling repositories
scry-core, scry-mame and scry-kb are checked out beside this one, which the editable scry-core
install in `CONTRIBUTING.md` and the comparison of the two servers' documents both assume.

## Checking a change

```sh
uv run ruff check .
uv run mypy --strict .
uv run mypy --strict --platform win32 .
uv run pytest -q
bash .githooks/pre-commit-test.sh
```

The commit hook is scry-core's, needs `jscpd` on the `PATH` (`git config core.hooksPath .githooks`
once per clone), and `uv run python -m scry_core.hook` runs it by hand. Tests against a real
emulator are opt-in: `CONTRIBUTING.md`, *Tests against a real emulator*.

## How work is done here

The habits below come from this setup's private instructions, repeated so a reader who does not
load those still gets them.

- English everywhere: code, comments, documents, commit messages.
- Conventional Commits; the body says why.
- A new test is seen failing first, by breaking the line it covers.
- No new check, hook or CI step is added without the maintainers asking for it.
- What ships is `main`'s tip: there is no release workflow and no tag. A change a client notices
  adds its line under `## Unreleased` in `CHANGELOG.md` in the same commit. A version bump or a
  tag happens only when the owner asks.
- The front README's stills are declared at their own shape, 150 high, and the site renders that
  README as the server's page; a test of the reference pages holds the sizes.

Pending work lives on the GitHub Projects board of `scry-mcp/scry-core`, which a session asks
through the `opt-board` agent or the `board` MCP and never by listing cards from memory. This
repository's live coordination is `.claude/plans/dosbox-x-upstream.coordination.md`, and the one
list of what is pending is `PENDIENTE.md` in scry-core's own `.claude/plans/`.

## Rules

Path-scoped rules live in `.claude/rules/` and load when a file they govern is opened.

The knowledge rows under `src/scry_dosbox_x/knowledge_index/` are sealed against `rows-lock.json`
there, so a row is written, read and sealed through the harness in `scry-kb` and never edited by
hand; a hand edit changes no seal, and a reworded sealed row is held back until it is read again.

- The harness, mandates, reports and source material the knowledge base was written from live in the private repository `scry-mcp/scry-kb`.
