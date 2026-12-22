# Documentation layout (V-model)

Every stage of the V-model pyramid is written as Gherkin markdown (`.feature` files).

| V-model stage | Location | Content |
|---|---|---|
| Requirements / acceptance | `docs/specs/` | User-facing requirements and acceptance scenarios |
| System design | `docs/system-design/` | System-level behavior feature files |
| Architecture design | `docs/architecture/` | Architecture-level feature files and diagrams |
| Detailed design (ADR) | `lib/<app>/<module>/adr/` | Architecture decision records, kept next to the module they concern |
| Implementation | `lib/` | Elixir source (`defmodule` per module, Mix convention) |
| Implementation plans | `artifacts/` | Plans, transcripts, and other build artifacts |
| Verification (tests) | `test/` | Unit, integration, system, and acceptance tests mirroring the specs |
