# What is LLM evaluation?

**LLM evaluation is the practice of measuring whether a language-model system does what its requirements say it should, using repeatable tests and evidence instead of impressions.** It covers the whole system (prompts, retrieval, tools, guardrails and the model), not only the quality of one answer.

## Why it matters

A demo that "looks fine" proves very little. Language models are non-deterministic, prompts change, models get upgraded, and users ask things nobody planned for. Without evaluation you find regressions from customer complaints. With it, you find them before release.

## The three questions every eval answers

1. **What should the system do?** Requirements, written so they can be tested.
2. **What did it actually do?** Observable evidence: the response, the tool calls, the state changes.
3. **Is that good enough to ship?** A threshold agreed before the run, not after.

## Offline and online evaluation

| | Offline | Online |
|---|---|---|
| When | Before release, on a fixed dataset | In production, on live traffic |
| Strength | Repeatable, comparable between versions | Finds failures your dataset never imagined |
| Weakness | Only as good as the dataset | Noisy, no ground truth, privacy limits |
| Use for | Release gates, regression tests | Monitoring, finding new failure modes |

You need both. Online failures become offline test cases (see [Error analysis](05-error-analysis.md)).

## Evaluate the system, not just the answer

For a chatbot, the final text may be most of what matters. For an agent it is not. An agent can produce a pleasant answer after calling the wrong tool, using the wrong argument or changing the wrong record. Evaluate each layer:

- **Retrieval:** did it fetch the right context? ([RAG evaluation](06-rag-evaluation.md))
- **Tool use:** right tool, right arguments, right order? ([Agent evaluation](04-agent-evaluation.md))
- **Answer:** correct, grounded, safe, on-format?
- **Operations:** latency, cost, error rate.

## Common mistakes

- Judging quality by reading a handful of outputs.
- Changing the pass threshold after seeing the results.
- Testing only the happy path.
- Treating one aggregate score as the whole story. A 92% average can hide a 0% on the cases that matter.
- Letting a model grade itself without checking the grader ([LLM-as-a-judge](03-llm-as-a-judge.md)).

## Next

Start with a [golden dataset](02-golden-datasets.md).

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
