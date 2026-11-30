# How do you build a golden dataset?

**A golden dataset is a curated set of test cases, each with an input and a known-good expected outcome or grading rule, that you reuse to compare every version of an AI system.** It is the single most valuable evaluation asset because every other technique (judges, regression gates, benchmarks) runs against it.

## What a good case contains

| Field | Purpose |
|---|---|
| `id` | Stable identifier so results can be compared across runs |
| `input` | The user message, or the full conversation so far |
| `expected` | The reference answer, the required tool calls, or a rubric |
| `requirement` | Which requirement this case proves (traceability) |
| `tags` | Category, difficulty, risk level, language |
| `source` | Where the case came from (spec, production log, red team) |

## Where cases come from

1. **Requirements.** Turn each requirement into at least one positive and one negative case.
2. **Production failures.** The best source. Every real failure becomes a regression case.
3. **Domain experts.** Ask the people who handle these questions what trips systems up.
4. **Synthetic generation.** Use a model to propose variations, then review them by hand. Never ship generated cases unreviewed.
5. **Adversarial cases.** Prompt injection, out-of-scope requests, malformed input.

## How big should it be?

Start small and representative. Fifty to a few hundred well-chosen cases beat thousands of near-duplicates. What matters is **coverage**: every requirement and every important failure category appears at least once. When you generate a large pool of candidates, select a smaller pack that maximises coverage and drop redundancy. [AgentEval](https://github.com/DTiapan/AgentEval) does this with a set-cover approach and floors for mandatory requirements.

## Keep it honest

- **Freeze versions.** A dataset that changes silently makes scores incomparable. Version it, and record a hash.
- **Separate dev and test cases.** If you tune prompts against every case, you have no unbiased measure left.
- **Prevent leakage.** Do not paste dataset examples into prompts or few-shot examples.
- **Label with care.** Where two reviewers disagree, write the rule that settles it.
- **Refresh.** Add new failure cases every release, retire cases that no longer reflect the product.

## Common mistakes

- Building the dataset from the cases the system already handles well.
- No negative cases (things the system must refuse or must not do).
- One reviewer, no agreement check.
- No link from case to requirement, so nobody knows what a failing case means.

## Next

[LLM-as-a-judge](07-llm-as-a-judge.md) for grading open-ended answers.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
