# What is LLM-as-a-judge, and when does it fail?

**LLM-as-a-judge means using a language model to grade another model's output against a rubric.** It scales human-style review to thousands of cases, but it is a measuring instrument that must itself be validated. An uncalibrated judge gives confident, wrong scores.

## When to use it

Use a judge when correctness cannot be checked by a rule: tone, helpfulness, faithfulness to a source, whether an answer addresses the question. Do **not** use a judge when a deterministic check works. Exact match, schema validation, arithmetic checks and "did it call tool X with argument Y" should be code, not opinion.

## How to build a reliable judge

1. **Write a narrow rubric.** One criterion per judge ("Is every claim supported by the provided context?"), not "Is this a good answer?".
2. **Define the scale with examples.** Show what a 1, a 3 and a 5 look like, or use pass/fail with clear conditions.
3. **Ask for reasoning before the verdict**, and store it. Reasoning helps you debug disagreements.
4. **Use structured output** so scores parse reliably.
5. **Calibrate against humans.** Have a person label 50 to 100 cases, run the judge on the same cases, and measure agreement (for example Cohen's kappa for categorical labels). If agreement is low, fix the rubric, not the threshold.
6. **Re-check after any change** to the judge model, rubric or prompt.

## Known failure modes

Research on judge models (for example Zheng et al., 2023, *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*) documents several systematic biases:

| Bias | What happens | Mitigation |
|---|---|---|
| Position bias | Prefers the first or second answer in a pairwise comparison | Run both orders, keep only consistent verdicts |
| Verbosity bias | Prefers longer answers | State that length is not quality; compare length against scores |
| Self-preference | Rates output from its own model family higher | Use a different model family as judge |
| Leniency | Gives passing scores too easily | Include hard negative examples in calibration |
| Prompt sensitivity | Small rubric wording changes shift scores | Freeze and version the rubric |

## When it fails outright

- The judge lacks the knowledge to know the answer is wrong.
- The rubric is vague, so the judge invents its own standard.
- The judge sees information the system under test did not, or the other way round.
- The score is used as ground truth for a decision nobody reviews.

For high-stakes decisions, route low-confidence or disputed cases to a human reviewer.

## Next

[Agent evaluation](11-agent-evaluation.md).

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
