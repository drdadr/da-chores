# Documentation layout (V-model)

Every stage of the V-model pyramid is written as Gherkin markdown (`.feature.md` files).
The scenarios inside each feature file are the executable tests — the feature
files are run directly — so the lowest level of whole feature files is the
detailed design (ADR).

| V-model stage | Location | Content |
|---|---|---|
| Requirements / acceptance | `docs/specs/` | User-facing requirements and acceptance scenarios |
| System design | `docs/system-design/` | System-level behavior feature files |
| Architecture design | `docs/architecture/` | Architecture-level feature files and diagrams |
| Detailed design (ADR) | `lib/<app>/<module>/adr/` | Architecture decision records, kept next to the module they concern — lowest whole-file level |
| Implementation | `lib/` | Elixir source (`defmodule` per module, Mix convention) |
| Verification (tests) | `test/` | Test runner executing the scenarios in the feature files |
| Implementation plans | `artifacts/` | Plans, transcripts, and other build artifacts |

## Traceability tags

Every `.feature.md` file must carry two tags so the V-model can be traced top to bottom:

- `@id:<PREFIX>-<NNN>` — unique identifier of the file, where `<PREFIX>` is the stage:
  `REQ` (docs/specs), `SYS` (docs/system-design), `ARC` (docs/architecture),
  `ADR` (module ADRs). `TST` is reserved for future per-scenario test IDs and is
  not used for now: the scenarios in the feature files are themselves the
  executable tests, so no separate test layer is needed.
- `@upstream:<ID>` — the `@id:` of the file in the stage directly above that this
  file refines. Repeat the tag once per upstream id. Root specs in `docs/specs/`
  are the top of the chain and use `@upstream:external` (the stakeholder need).

Example:

```gherkin
@id:SYS-001
@upstream:REQ-001
@upstream:REQ-002
Feature: Chore scheduling
  ...
```
