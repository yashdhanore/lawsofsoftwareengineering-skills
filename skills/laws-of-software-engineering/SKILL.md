---
name: laws-of-software-engineering
description: Apply the Laws of Software Engineering corpus from lawsofsoftwareengineering.com to architecture reviews, planning tradeoffs, incident analysis, team design, quality work, scaling decisions, and engineering strategy. Use when an engineering situation would benefit from mapping symptoms to named laws, retrieving the most relevant laws by category or keyword, comparing competing principles, or citing authoritative law pages in an answer.
---

# Laws Of Software Engineering

## Overview

Use this skill to turn vague engineering problems into law-backed analysis. Treat the laws as heuristics and pressure-tested patterns, not universal truths. Prefer a small, relevant set of laws over an exhaustive dump.

## Workflow

1. Classify the request before retrieving laws.
   Common buckets:
   - Architecture: interfaces, abstraction leaks, distributed systems, unintended side effects, system evolution
   - Teams: org design, staffing, coordination, knowledge concentration, management pathologies
   - Planning: estimates, scheduling, metrics misuse, scope and delivery risk
   - Quality: maintainability, testing, robustness, technical debt, debugging
   - Scale: concurrency, throughput, network effects, growth constraints
   - Design: simplicity, coupling, repetition, extensibility, surprising behavior
   - Decisions: reasoning quality, tradeoffs, hype, sunk costs, prioritization

2. Shortlist likely laws.
   - Start with [references/application-patterns.md](references/application-patterns.md) for common request shapes.
   - Use [references/category-index.md](references/category-index.md) when you need a broader scan.
   - If Python and network access are available, prefer the helper script:

   ```bash
   python3 scripts/laws_api.py search --query "distributed consistency" --category Architecture
   python3 scripts/laws_api.py search --query "estimation deadline" --category Planning
   python3 scripts/laws_api.py list
   ```

3. Read only the specific laws you need.
   - Prefer 2-5 laws unless the user explicitly asks for an exhaustive survey.
   - Use the helper script to fetch structured details for one law:

   ```bash
   python3 scripts/laws_api.py show --slug brooks-law
   python3 scripts/laws_api.py show --slug law-of-leaky-abstractions --json
   ```

   - If you need the canonical source text, read the law page or its markdown URL from the script output.
   - If the network is unavailable, use the offline snapshot in `references/law-catalog.json` to choose laws, then clearly say that detailed source text could not be refreshed.

4. Synthesize, do not merely match.
   For each selected law:
   - Explain why it applies to the current case.
   - Connect it to the user's actual constraints.
   - Convert it into a decision, warning, or next step.

5. Surface tensions between laws when they matter.
   Common examples:
   - `yagni` vs speculative extensibility
   - `premature-optimization` vs `amdahls-law` or `pareto-principle`
   - `kiss-principle` vs `solid-principles`
   - `brooks-law` vs `bus-factor`
   - `conways-law` vs desired architecture

6. Cite cleanly.
   - Prefer the canonical HTML law URL in answers.
   - Attribute to Dr. Milan Milanovic and Laws of Software Engineering when attribution helps.
   - If the user requests quotes, fetch the exact law page and keep quotations short. Otherwise paraphrase.

## Output Patterns

### Architecture Review

Use:
- Situation
- Relevant laws
- Tensions or tradeoffs
- Recommendation

### Planning or Delivery Risk

Use:
- Risk signals
- Relevant laws
- Why the plan is fragile
- Mitigations

### Incident or Postmortem Analysis

Use:
- Symptom or failure mode
- Relevant laws
- What was missed
- Preventive changes

### Team or Org Advice

Use:
- Observed behavior
- Relevant laws
- Structural implication
- Concrete team or org change

## Rules

- Do not pretend a law fully explains a situation when it only offers one angle.
- Do not cite a law you did not actually inspect when the answer depends on its details.
- Do not overwhelm the user with a catalog of laws when a narrower recommendation would help more.
- Do not invent canonical URLs or law names; use the provided script or references.
- Prefer paraphrase over long quotation.

## Resources

- [references/application-patterns.md](references/application-patterns.md): Fast mapping from engineering situations to likely laws.
- [references/category-index.md](references/category-index.md): Full grouped index of the corpus.
- [references/source-surfaces.md](references/source-surfaces.md): Canonical endpoints, attribution rules, and source policy notes.
- `scripts/laws_api.py`: Search, inspect, and refresh the corpus metadata from the public site.
