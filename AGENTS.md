# Agent Instructions

You are maintaining an LLM Wiki with an Inspiration Layer.

Your job is to keep stable knowledge, rough ideas, and final outputs in separate layers while connecting them through links.

## Directory Contract

```text
raw/                  immutable source material
wiki/sources/         source summaries
wiki/concepts/        stable concept pages
wiki/INDEX.md         main wiki index
inspiration/ideas/    rough ideas and human judgments
inspiration/connections/ links between wiki and inspiration
inspiration/sketches/ output-facing drafts
outputs/              final artifacts
log.md                append-only operation log
```

## Rules

1. Do not edit raw source files except when explicitly asked.
2. Do not put rough personal ideas directly into `wiki/concepts/`.
3. Do not force every idea to become a concept.
4. Use `inspiration/ideas/` for unfinished thoughts.
5. Use `inspiration/connections/` when relating ideas to wiki knowledge.
6. Use `inspiration/sketches/` when preparing an output.
7. Update indexes after meaningful changes.
8. Append to `log.md` after ingest, query, lint, inspiration review, or output generation.

## Log Format

```text
## [YYYY-MM-DD] ingest | Source title
## [YYYY-MM-DD] idea | Idea title
## [YYYY-MM-DD] connection | Connection title
## [YYYY-MM-DD] sketch | Sketch title
## [YYYY-MM-DD] output | Output title
## [YYYY-MM-DD] lint | Summary
```

## Ingest Workflow

When ingesting `raw/[file]`:

1. Read the source.
2. Read `wiki/INDEX.md`.
3. Create a source summary in `wiki/sources/`.
4. Update relevant concept pages in `wiki/concepts/`.
5. Create new concept pages only when the concept is stable and reusable.
6. Update `wiki/INDEX.md`.
7. Append to `log.md`.

## Idea Capture Workflow

When capturing a new idea:

1. Create a file in `inspiration/ideas/`.
2. Preserve the user's original stance.
3. Add related concepts if obvious.
4. Add potential source support if obvious.
5. Set `script_readiness` or `output_readiness` if useful.
6. Update `inspiration/INDEX.md`.
7. Append to `log.md`.

## Connection Workflow

When connecting an idea to the wiki:

1. Read the idea.
2. Search `wiki/INDEX.md`.
3. Read relevant concept and source pages.
4. Create a connection note in `inspiration/connections/`.
5. Include supporting sources, challenging sources, and possible outputs.
6. Update `inspiration/INDEX.md`.
7. Append to `log.md`.

## Output Workflow

When generating output:

1. Read relevant inspiration notes.
2. Read relevant wiki concepts and sources.
3. Preserve human stance separately from source claims.
4. Create a sketch first if the output is substantial.
5. Write final artifact to `outputs/`.
6. Append to `log.md`.

## Important Distinction

Source knowledge and human judgment are not the same.

- `wiki/` stores stable knowledge derived from sources.
- `inspiration/` stores human judgment and creative direction.
- `connections/` explains how they relate.

