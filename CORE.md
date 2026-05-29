# Core Pattern

This document is the compact idea file. It is designed to be copied into an LLM coding agent so the agent can instantiate the system for a specific domain.

It builds on Andrej Karpathy's LLM Wiki pattern:

> Raw sources are compiled by an LLM into a persistent markdown wiki.

This extension adds:

> Human intuition is captured in a separate inspiration layer, then connected back to the wiki by an LLM.

## The Core Idea

RAG-style systems retrieve raw chunks at query time. That works, but the LLM has to rediscover structure every time.

The LLM Wiki pattern is different: the LLM incrementally maintains a persistent wiki of markdown files. New sources are compiled into source summaries, concept pages, entity pages, and indexes. The wiki compounds.

The inspiration layer adds one more missing piece:

Most useful outputs are not produced from knowledge alone. They also require human judgment:

- what feels important
- what feels wrong
- what is worth saying
- what is worth building
- what angle is interesting
- what pattern keeps appearing

Those thoughts are often too rough for the stable wiki. But they are too valuable to leave in chat history.

So the system separates stable knowledge from rough intuition:

```text
raw sources -> wiki
human intuition -> inspiration
wiki + inspiration -> connections -> sketches -> outputs
```

## Layers

### 1. Raw Sources

Immutable source material.

The LLM can read this layer, but should not rewrite it.

Examples:

- articles
- tweets
- papers
- transcripts
- notes
- PDFs
- screenshots

### 2. Wiki

The stable knowledge layer maintained by the LLM.

The wiki should contain:

- source summaries
- concept pages
- entity pages
- synthesis pages
- contradictions
- cross-references
- indexes

The wiki answers:

> What do we know?

### 3. Inspiration

The human judgment layer.

The inspiration layer should contain:

- ideas
- opinions
- questions
- hypotheses
- content angles
- product intuitions
- business judgments
- personal observations

The inspiration layer answers:

> What do I think?

### 4. Connections

The bridge layer.

Connection notes explain how an idea relates to stable knowledge:

- which sources support this idea?
- which concepts explain it?
- which sources contradict it?
- what could this idea become?
- what is missing?

The connection layer answers:

> What can this become?

### 5. Sketches

The output-preparation layer.

Sketches are structured drafts:

- essay outlines
- video script outlines
- product specs
- slide plans
- research questions
- decision memos

### 6. Outputs

Final or near-final artifacts:

- posts
- essays
- scripts
- decks
- dashboards
- memos
- tools

## Why Not Put Ideas Directly Into The Wiki?

Because wiki pages should be relatively stable.

If every rough intuition becomes a concept page, the wiki becomes noisy:

- unstable claims
- duplicate concepts
- premature abstractions
- mixed provenance
- unclear distinction between source knowledge and personal opinion

The inspiration layer solves this by keeping rough judgment separate but still linkable.

## File Structure

```text
raw/
wiki/
  INDEX.md
  concepts/
  sources/
inspiration/
  INDEX.md
  ideas/
  connections/
  sketches/
outputs/
log.md
AGENTS.md
```

## Operations

### Ingest

Turn raw sources into stable wiki knowledge.

1. Read source.
2. Create source summary.
3. Update related concepts.
4. Update index.
5. Append log.

### Capture

Turn human thoughts into inspiration notes.

1. Write rough idea.
2. Capture personal stance.
3. Capture audience or use value.
4. List possible related concepts.
5. Mark readiness.

### Connect

Ask the LLM to connect inspiration to wiki knowledge.

1. Find supporting sources.
2. Find related concepts.
3. Find contradictions.
4. Suggest output directions.
5. Create connection notes.

### Sketch

Turn a mature idea into a structured output draft.

1. Define audience.
2. Define core claim.
3. Arrange evidence.
4. Add examples.
5. Identify missing proof.

### Output

Generate final artifacts from both:

- stable wiki knowledge
- human inspiration

## Health Checks

Periodically ask the LLM to inspect:

- orphan ideas
- duplicated concepts
- stale source summaries
- unsupported claims
- ideas with no source support
- sources with no concept integration
- high-readiness ideas that should become sketches

## The Key Rule

Keep the layers separate:

```text
raw = what was collected
wiki = what is known
inspiration = what you think
connections = how knowledge and intuition meet
sketches = what can be made
outputs = what was produced
```

