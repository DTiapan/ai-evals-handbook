# AI evals FAQ

Short, self-contained answers. Each links to the chapter with the detail.

## What is LLM evaluation?
Measuring whether a language-model system meets its requirements, using repeatable tests and evidence instead of impressions. It covers prompts, retrieval, tools and guardrails as well as the model. [Chapter 1](01-what-is-llm-evaluation.md)

## What is an eval?
A repeatable test that runs a system on defined inputs and scores the outputs against expected results or a rubric. One eval is a test case, and a set of cases is a dataset.

## What is a golden dataset?
A curated set of test cases with known-good expected outcomes or grading rules, reused to compare every version of a system. [Chapter 4](04-golden-datasets.md)

## How many test cases do I need?
Enough to cover every requirement and important failure category at least once. Fifty to a few hundred reviewed cases is a sensible start. Coverage matters more than count.

## What is LLM-as-a-judge?
Using a language model to grade another model's output against a rubric. It scales review but must be calibrated against human labels. [Chapter 7](07-llm-as-a-judge.md)

## When does LLM-as-a-judge fail?
When the rubric is vague, when the judge lacks the knowledge to spot an error, and through known biases: position bias, verbosity bias and self-preference. [Chapter 7](07-llm-as-a-judge.md)

## How do I evaluate an AI agent?
Check what it did: task completion, tool choice and arguments, and the trajectory, then the final answer. An agent's self-report is not evidence. [Chapter 11](11-agent-evaluation.md)

## What is black-box agent evaluation?
Testing an agent through its public interface and judging only observable behaviour. It tests what users actually get and works on any agent.

## What does "unverifiable" mean in an eval result?
The test could not prove the requirement from observable evidence. It is reported separately from pass and fail so unchecked claims are not counted as passes. [Chapter 11](11-agent-evaluation.md)

## How do I know if one system is really better than another?
Run both on the same cases and analyse the per-case differences with a standard error or McNemar's exact test. A paired comparison is tighter than comparing two averages. [Chapter 9](09-statistics-for-evals.md)

## What is the difference between pass@k and pass^k?
pass@k is the chance that at least one of k attempts succeeds, and it rises with k. pass^k is the chance that all k attempts succeed, and it falls with k. Use pass^k when consistency matters. [Chapter 9](09-statistics-for-evals.md)

## What is error analysis?
Reading real failures, grouping them into named categories, counting them, and fixing the largest first. [Chapter 3](03-error-analysis.md)

## How do I reduce hallucinations?
Find where they start. Many come from missing or poorly managed context rather than the model itself. Trace failures to the retrieved context, fix the largest category, and add a regression case. [Chapter 3](03-error-analysis.md)

## How do I evaluate RAG?
Measure retrieval (recall@k, precision@k, MRR, nDCG) and generation (faithfulness, answer relevance, citation validity, abstention) separately, then end to end. [Chapter 10](10-rag-evaluation.md)

## What is an eval gate?
An automated CI/CD check that blocks a release when evaluation results fall below thresholds set in advance. [Chapter 12](12-ci-eval-gates.md)

## Should I use a benchmark or my own dataset?
Both. Public benchmarks give a common baseline for comparing methods. Your own golden dataset decides whether your system is ready for your users.

## Which tools can I use?
Open-source options include [DeepEval](https://github.com/confident-ai/deepeval) for metric-based tests and this author's [AgentEval](https://github.com/DTiapan/AgentEval) for requirements-first agent evaluation. The handbook is tool-agnostic.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
