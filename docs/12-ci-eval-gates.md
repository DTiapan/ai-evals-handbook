# How do you put evaluation into CI/CD?

**An eval gate is an automated check that blocks a release when evaluation results fall below thresholds you set in advance.** It turns evaluation from a report people may read into a rule the pipeline enforces.

## What to gate on

| Gate | Example rule |
|---|---|
| Pass rate on critical cases | 100% of safety and compliance cases pass |
| Overall pass rate | No lower than the current release minus an agreed margin |
| Regression | No case that passed in the last release now fails |
| Retrieval quality | Recall@k at or above the agreed floor ([RAG evaluation](10-rag-evaluation.md)) |
| Latency and cost | p95 latency and cost per task within budget |

Critical cases get a hard floor. Everything else can use a margin so normal variation does not block every build.

## Handling non-determinism

Model outputs vary between runs. Options, from cheapest to strongest:

1. Set temperature to a low value for eval runs, where your product allows it.
2. Run each case several times and gate on the pass rate, not a single run.
3. Separate "flaky" cases and track them, rather than deleting them.

## Keep it fast and affordable

- Run a **small smoke pack** on every pull request and the **full suite** nightly or before release.
- Cache deterministic checks. Spend model calls on what needs them.
- Record cost per run so the gate itself does not become a budget problem.

## Rules that keep gates trustworthy

- **Set thresholds before the run.** Moving a threshold after a failure defeats the gate.
- **Freeze the dataset version** used for a release decision.
- **Make failures readable.** The gate output should list failing cases and the requirement each one covers.
- **Review the gate itself** when the product changes. A gate that never fails is probably not testing enough.
- **Count unverifiable results** as a coverage gap, not a pass ([Agent evaluation](11-agent-evaluation.md)).

## After release

Gates catch known failure types. Monitoring and [error analysis](03-error-analysis.md) of production traffic find the new ones, and each becomes a case in the next release's suite.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
