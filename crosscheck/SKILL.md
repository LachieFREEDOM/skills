---
name: crosscheck
description: >-
  Use when a claim, plan, research brief, code assertion, estimate or news item
  needs an independent falsification or evidence audit, run as a separate job
  on a different model family from the author. Not for creative drafting,
  shipping code or ops actions.
---
# Crosscheck (independent falsification)

## When to use
Use when you or the owner need an independent check of a brief. Run it as a separate job on a different model family from the author, passing claim, evidence and scope. Use it to check, verify, falsify or evidence-audit a claim, plan, design, research result, code assertion, estimate, comparison or news item. Do not use it for creative drafting, shipping code or ops actions. The author never certifies its own answer; if no independent run is available, mark the brief UNVERIFIED and waiting.

## Required inputs
- The claim or question to verify (verbatim if possible)
- Scope limits if any (jurisdiction, date window, repos, tickers)
- Success bar if stated (for example "primary sources only", "regulatory filing required")

If inputs are missing, ask once; do not invent the claim.

## Source hierarchy (prefer earlier)
1. Statute, regulation or court opinion text
2. Official filing (regulator database, company investor page, agency docket)
3. Peer-reviewed paper or preprint with a stable ID (DOI, PMID, arXiv)
4. Canonical code, commit, release tag or signed package
5. Primary post or speech text (full text, not a paraphrase)
6. Reputable secondary reporting (use only to locate primaries)
7. Model prior or memory: never evidence

Mark anything that cannot be checked against (1)-(5) as **UNVERIFIED**.

## Search connectors are leads only
Literature, filing and web-search connectors may sit on third-party hosts. Treat their hits as leads. Cite a DOI, PMID, arXiv ID or accession number and fetch the primary page (publisher, PubMed, arXiv abstract, or the filing itself) before treating a paper or filing as verified. Search-connector JSON alone is never the paper or the filing.

## Platform rules
- **Social posts:** evidence of speech only (what was posted, when, by which handle). Not proof the content is true.
- **Chat tools:** transport only, never a source.
- **No send, deploy, login, bookmark, message or webhook actions** while running this skill.

## Method
1. Restate the claim in one sentence.
2. List what would falsify it.
3. Query primaries first; cite dated URLs or IDs.
4. Separate **Observation** (what the source says) from **Inference** (what follows) from **Opinion** (judgment).
5. State the strongest alternative explanation.
6. State which option the evidence favours and **Confidence** 0-100.
7. Rank issues by consequence, not count.
8. Gaps become **UNVERIFIED** (never invent).

## Output sections (required)
- **Observation**
- **Inference**
- **Opinion**
- **Confidence** (0-100)
- **Sources** (dated primary links or IDs)
- **UNVERIFIED** (explicit list, or "none")

## Stop conditions
Do not publish, message externally, spend, deploy, connect services, or reveal secrets while running this skill.
