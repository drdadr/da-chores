# Tools

Repo tooling that is not part of the Elixir app.

## vmodel_lint.py

Sanity checks and ID allocation for the V-model `.feature.md` files
(see `docs/README.md` for the layout and tag convention).

Requires Python 3 (standard library only).

```bash
# Run all checks (exit 1 on errors; warnings only fail with --strict)
python3 tools/vmodel_lint.py check
python3 tools/vmodel_lint.py check --strict

# Allocate the newest unused ID for a stage prefix (REQ, SYS, ARC, ADR).
# Only this command increments tools/vmodel-index.json.
python3 tools/vmodel_lint.py next-id REQ

# Retire an ID so it is never reissued
python3 tools/vmodel_lint.py retire REQ-002
```

Checks performed by `check`:

0. Every `.feature.md` is a Markdown with Gherkin (MDG) document: it has a
   `# Feature` header and uses backtick-wrapped tags such as `` `@id:REQ-001` ``
   (see <https://github.com/cucumber/gherkin/blob/main/MARKDOWN_WITH_GHERKIN.md>) (fail).
1. Every `.feature.md` has exactly one well-formed, unique `@id:` tag (fail).
2. Every non-root item has at least one `@upstream:` link to a real ID;
   root specs (`docs/specs/`) use `@upstream:external` (fail).
   Dangling upstream references are failures.
3. Every item except the lowest stage (`ADR`) has at least one downstream
   item linking to it (warn only).
4. Prefix matches the expected directory for the stage (warn only).

The index file `tools/vmodel-index.json` records all issued IDs
(`used`), retired IDs (`retired`, never reissued), and per-prefix
counters. It is only modified by `next-id` and `retire`.

## Tests

```bash
python3 tools/test_vmodel_lint.py
```
