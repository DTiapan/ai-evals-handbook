# AI Evals Handbook

**A practical, evidence-driven handbook for evaluating AI agents and LLM systems: golden datasets, LLM-as-a-judge, agent and RAG evaluation, error analysis and CI eval gates.**

Written by [Ajas Bakran](https://github.com/DTiapan), an AI engineer working on LLM evaluation, AI agents and RAG. Each chapter opens with a direct answer and ends with common mistakes, so you can read one in five minutes.

> **Build → Evaluate → Break → Learn → Document**

## Chapters

The outline has 16 chapters in workflow order. Eight are written. The rest are listed so you know what is coming, and they are marked **Planned** until they exist.

| # | Chapter | Question it answers | Status |
|---|---|---|---|
| 1 | [What is LLM evaluation?](docs/01-what-is-llm-evaluation.md) | What does evaluating an LLM system involve? | Written |
| 2 | Vocabulary and the anatomy of an eval | What are tasks, trials, graders and suites? | Planned |
| 3 | [Error analysis](docs/03-error-analysis.md) | How do I find out why it fails? | Written |
| 4 | [Golden datasets](docs/04-golden-datasets.md) | How do I build one? | Written |
| 5 | Graders: code, model and human | Which grader fits which check? | Planned |
| 6 | Classic metrics and when they fail | When do exact match and similarity scores mislead? | Planned |
| 7 | [LLM-as-a-judge](docs/07-llm-as-a-judge.md) | When can I trust a model as grader, and when not? | Written |
| 8 | Human annotation and agreement | How do I label data and measure agreement? | Planned |
| 9 | [Statistics for evals](docs/09-statistics-for-evals.md) | How do I know a score difference is real? | Written |
| 10 | [RAG evaluation](docs/10-rag-evaluation.md) | How do I measure retrieval and grounding? | Written |
| 11 | [Agent evaluation](docs/11-agent-evaluation.md) | How do I evaluate what an agent did? | Written |
| 12 | [CI eval gates](docs/12-ci-eval-gates.md) | How do I stop regressions shipping? | Written |
| 13 | Production: tracing, online evals and drift | How do I evaluate a live system? | Planned |
| 14 | Safety and adversarial evaluation | How do I test for injection and misuse? | Planned |
| 15 | Benchmarks and their limits | When can I trust a public benchmark? | Planned |
| 16 | Eval operations, cost and governance | Who owns evals and what do they cost? | Planned |

Also available: the [FAQ](docs/faq.md) and runnable [examples](examples/evalstats.py). Planned appendix: tools comparison, glossary, worked case studies and interview preparation.

## How the handbook stays honest

- **Evidence over opinions.** Claims rest on experiments, benchmarks, implementation results or clearly identified external sources.
- **Concepts before tools.** Tools change quickly, so tool statements will carry a "last verified" date and be treated as replaceable examples.
- **Planned means not written.** A chapter is only marked Written once it exists in this repository.

## Principles

1. **Evaluate the system, not just the final answer.** For agents, include trajectory, tool use, safety and operational behaviour.
2. **Failure analysis is first-class.** A useful evaluation explains *why* a system failed, not only a score.
3. **Reproducibility matters.** Document datasets, criteria and configuration so experiments can be repeated.
4. **Production changes the problem.** Latency, cost, observability, regression risk and safety matter alongside model quality.

## Open-source projects that use these ideas

- [AgentEval](https://github.com/DTiapan/AgentEval): requirements-first agent evaluation with PASS, FAIL and UNVERIFIABLE verdicts.
- [Recall](https://github.com/DTiapan/Recall): a full-stack RAG system with hybrid retrieval, a golden dataset and eval gates.
- [AI Agents Handbook](https://github.com/DTiapan/ai-agents-handbook): tutorials and example agents.

## Cite this handbook

GitHub's "Cite this repository" button reads [`CITATION.cff`](CITATION.cff).

## About the author

**Ajas Bakran** | AI Engineer | LLM evaluation, AI agents, RAG | Senior Engineering Lead, Pune

[GitHub](https://github.com/DTiapan) · [LinkedIn](https://linkedin.com/in/ajasbakran) · [Newsletter: Grow with AI](https://growithai.substack.com/) · [YouTube](https://www.youtube.com/@grow_with_ai_now)
