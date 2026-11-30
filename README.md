# AI Evals Handbook

**A practical, evidence-driven handbook for evaluating AI agents and LLM systems: golden datasets, LLM-as-a-judge, agent and RAG evaluation, error analysis and CI eval gates.**

Written by [Ajas Bakran](https://github.com/DTiapan), an AI engineer working on LLM evaluation, AI agents and RAG. Each chapter opens with a direct answer and ends with common mistakes, so you can read one in five minutes.

> **Build → Evaluate → Break → Learn → Document**

## Start here

| Chapter | Question it answers | Status |
|---|---|---|
| [1. What is LLM evaluation?](docs/01-what-is-llm-evaluation.md) | What does evaluating an LLM system involve? | Written |
| [2. Golden datasets](docs/02-golden-datasets.md) | How do I build one? | Written |
| [3. LLM-as-a-judge](docs/03-llm-as-a-judge.md) | When can I trust a model as grader, and when not? | Written |
| [4. Agent evaluation](docs/04-agent-evaluation.md) | How do I evaluate what an agent did? | Written |
| [5. Error analysis](docs/05-error-analysis.md) | How do I find out why it fails? | Written |
| [6. RAG evaluation](docs/06-rag-evaluation.md) | How do I measure retrieval and grounding? | Written |
| [7. CI eval gates](docs/07-ci-eval-gates.md) | How do I stop regressions shipping? | Written |
| [FAQ](docs/faq.md) | Short answers to common questions | Written |

## Planned

These topics are not written yet. They are listed so you know what is coming, not as existing content.

- Trajectory and planning evaluation in depth
- Safety evals, red teaming, prompt injection testing
- Judge calibration with worked examples
- Observability, tracing and production monitoring
- Frameworks and benchmarks comparison

## Principles

1. **Evidence over opinions.** Claims should rest on experiments, benchmarks, implementation results or clearly identified external sources.
2. **Evaluate the system, not just the final answer.** For agents, include trajectory, tool use, safety and operational behaviour.
3. **Failure analysis is first-class.** A useful evaluation explains *why* a system failed, not only a score.
4. **Reproducibility matters.** Document datasets, criteria and configuration so experiments can be repeated.
5. **Production changes the problem.** Latency, cost, observability, regression risk and safety matter alongside model quality.

## Open-source projects that use these ideas

- [AgentEval](https://github.com/DTiapan/AgentEval): requirements-first agent evaluation with PASS, FAIL and UNVERIFIABLE verdicts.
- [Recall](https://github.com/DTiapan/Recall): a full-stack RAG system with hybrid retrieval, a golden dataset and eval gates.
- [AI Agents Handbook](https://github.com/DTiapan/ai-agents-handbook): tutorials and example agents.

## Cite this handbook

GitHub's "Cite this repository" button reads [`CITATION.cff`](CITATION.cff).

## About the author

**Ajas Bakran** | AI Engineer | LLM evaluation, AI agents, RAG | Senior Engineering Lead, Pune

[GitHub](https://github.com/DTiapan) · [LinkedIn](https://linkedin.com/in/ajasbakran) · [Newsletter: Grow with AI](https://growithai.substack.com/) · [YouTube](https://www.youtube.com/@grow_with_ai_now)
