# LLM Wiki + Inspiration Layer

A file-first personal knowledge and idea system for LLM agents.

This project extends Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern with an additional **Inspiration Layer**: a place for human intuition, unfinished thoughts, content angles, product hypotheses, business judgments, and other ideas that should not be forced into the stable wiki too early.

Karpathy's pattern answers:

> How can an LLM compile raw sources into a persistent, interlinked markdown wiki?

This extension adds:

> How can an LLM connect that stable wiki with a person's rough ideas, judgments, and creative directions?

## Core Difference

The original LLM Wiki pattern:

```text
raw sources -> wiki -> queries / outputs
```

This extension:

```text
raw sources -> wiki
human intuition -> inspiration
wiki + inspiration -> connections -> sketches -> outputs
```

The wiki answers:

> What do we know?

The inspiration layer answers:

> What do I think?

The connection layer answers:

> What can this become?

## Why Add An Inspiration Layer?

Most knowledge systems are good at storing external information:

- articles
- papers
- tweets
- meeting notes
- source summaries
- concept pages

But creation and decision-making need another kind of material:

- intuition
- taste
- half-formed ideas
- content angles
- product hypotheses
- business judgments
- questions that are not ready to become concepts

If you put these directly into the wiki, the stable knowledge layer becomes noisy.

If you leave them in chat history or random notes, they do not compound.

The inspiration layer keeps human judgment separate from stable knowledge, while still making it linkable, searchable, and usable by LLM agents.

## Directory Structure

```text
.
├── AGENTS.md
├── CORE.md
├── README.md
├── raw/
│   └── README.md
├── wiki/
│   ├── INDEX.md
│   ├── concepts/
│   │   └── _TEMPLATE.md
│   └── sources/
│       └── _TEMPLATE.md
├── inspiration/
│   ├── INDEX.md
│   ├── ideas/
│   │   └── _TEMPLATE.md
│   ├── connections/
│   │   └── _TEMPLATE.md
│   └── sketches/
│       └── _TEMPLATE.md
├── outputs/
│   └── README.md
├── examples/
│   └── README.md
└── tools/
    ├── wiki_search.py
    └── wiki_stats.py
```

## Layers

### Raw Sources

Immutable source material. The LLM reads from this layer but does not edit it.

Examples:

- clipped articles
- tweets
- PDFs
- transcripts
- reports
- datasets

### Wiki

The LLM-maintained stable knowledge layer.

Examples:

- source summaries
- concept pages
- topic maps
- contradiction notes
- synthesis pages

### Inspiration

The human-maintained idea layer, assisted by the LLM.

Examples:

- rough ideas
- content angles
- business hypotheses
- personal judgments
- product intuitions
- questions worth exploring

### Connections

The bridge between wiki and inspiration.

Examples:

- this idea is supported by these sources
- this concept can become this content angle
- these three ideas form a series
- this source challenges this assumption

### Sketches

Output-facing drafts.

Examples:

- video scripts
- article outlines
- product specs
- workshop structures
- slide deck plans

### Outputs

Final or near-final artifacts.

Examples:

- essays
- short-form scripts
- slide decks
- charts
- decision memos
- product proposals

## Basic Workflow

### 1. Ingest Sources

Add raw material to `raw/`, then ask the LLM agent to compile it:

```text
Ingest raw/[file].
Create or update wiki/sources/.
Update related wiki/concepts/.
Update wiki/INDEX.md.
Append to log.md.
```

### 2. Capture Inspiration

Add rough ideas to `inspiration/ideas/`.

Do not wait until the idea is complete. The purpose of this layer is to preserve early judgment.

### 3. Connect Ideas To Knowledge

Ask the LLM:

```text
Find wiki concepts and source summaries related to this idea.
What supports it?
What challenges it?
What output could this become?
```

### 4. Create Sketches

When an idea has enough support and direction, turn it into a sketch.

### 5. Produce Outputs

Generate final artifacts from both stable wiki knowledge and human inspiration.

## Example

See [`examples/`](examples/) for a minimal end-to-end example:

```text
source summary -> concept -> idea -> connection -> sketch
```

It demonstrates the core distinction:

- wiki stores stable knowledge
- inspiration stores human judgment
- connections explain how they relate
- sketches prepare outputs

## Design Principle

Do not mix stable knowledge and human intuition too early.

Use separate layers:

```text
wiki = stable knowledge
inspiration = human judgment
connections = LLM-discovered bridges
outputs = final artifacts
```

## Attribution

This project is based on Andrej Karpathy's LLM Wiki pattern:

- <https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>

This is an extension, not a replacement. The main added concept is the **Inspiration Layer**.
