# AGENTS.md — da-chores

## What this repo is

An Elixir (Mix) application skeleton (`lib/`, `test/`) documented with a
V-model BDD approach: every stage of the V is written as Gherkin markdown
(`.feature.md`) and traced top to bottom with tags.

## V-model documentation convention

Full layout and tag convention: [docs/README.md](docs/README.md). Summary:

- Feature files are Markdown with Gherkin (MDG) `.feature.md` documents:
  `# Feature:` / `## Scenario:` headers, `* Given/When/Then` list steps,
  backtick-wrapped tags — see [docs/README.md](docs/README.md) and the
  [Cucumber MDG spec](https://github.com/cucumber/gherkin/blob/main/MARKDOWN_WITH_GHERKIN.md).
- All Markdown documentation uses semantic line breaks: one sentence per line.

- Stages: `REQ` (`docs/specs/`) → `SYS` (`docs/system-design/`) →
  `ARC` (`docs/architecture/`) → `ADR` (`lib/<app>/<module>/adr/`, the lowest
  whole-file level). The scenarios inside each feature file are the
  executable tests; `TST` is reserved for future per-scenario test IDs and
  is not used for now.
- Every `.feature.md` carries `@id:<PREFIX>-<NNN>` (unique) and one or more
  `@upstream:<ID>` tags. Root specs use `@upstream:external`.
- IDs are allocated only via `tools/vmodel_lint.py next-id`; never edit
  `tools/vmodel-index.json` by hand.

## Tooling

- The app is Elixir/Mix. Repo tooling (docs linting, ID allocation) is
  Python 3, standard library only — no dependencies to install.
- Lint / sanity-check all feature files (exit 1 on errors):

  ```bash
  python3 tools/vmodel_lint.py check           # warnings allowed
  python3 tools/vmodel_lint.py check --strict  # warnings fail too
  ```

- Allocate a new ID (only command that increments the index):

  ```bash
  python3 tools/vmodel_lint.py next-id REQ     # -> REQ-001, REQ-002, ...
  python3 tools/vmodel_lint.py retire REQ-002
  ```

- Run the tool tests:

  ```bash
  python3 tools/test_vmodel_lint.py
  ```

- Tool usage details: [tools/README.md](tools/README.md).

## Working agreements

- Run `python3 tools/vmodel_lint.py check` before committing new or edited
  `.feature.md` files.
- Keep `tools/vmodel-index.json` changes to what `next-id` / `retire` write.
