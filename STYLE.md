# Style

Follows: style guide v1.2 (ai-working-practices)

- **Scope**: Applies to anything made to be read or used — public sites, docs, READMEs, API notices, and owner-facing reports or dashboards. Working material (task boards, commit messages, internal notes) follows its own conventions.
- **Tone & wording**: Calm, direct, utilitarian, and factual. Plain reader words, short sentences, no sales language, hype, emoji, or exclamation marks. Keep internal task/decision IDs and builder jargon out of reader-facing text.
- **Claims**: Keep what exists now (the national index, Kāpiti and Porirua council builds, public map, and free MCP service) clearly separate from what is planned (hosted full service, paid exports, additional council layers, Australia). Label each value as published, derived, or modelled. Avoid completeness words ("every", "all", "100%") unless literally true of the rows in the database.
- **Spelling**: New Zealand English (`metre`, `Paraparaumu`, `programme`, `licence`, `cadastral`, `Māori` with macrons).
- **UI & accessibility**: Lead with what matters at a glance with zero redundant information or restated defaults. System sans-serif (`Inter` / system UI) for prose and labels; monospace (`JetBrains Mono` / `Fira Code`) for parcel IDs, SQL queries, coordinates, elevations (`RL`), and SHA-256 hashes. High-contrast surfaces meeting WCAG AA, zero theme flicker or layout shift on load/navigation, and `shadcn/ui` accessible primitives for new web UI where applicable (the existing zero-dependency WebGL map keeps its own minimal controls).
