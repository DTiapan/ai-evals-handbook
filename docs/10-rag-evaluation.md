# How do you evaluate a RAG system?

**Evaluate retrieval and generation separately, then together.** Retrieval asks "did we fetch the right passages?". Generation asks "is the answer faithful to those passages and does it answer the question?". A good answer from bad retrieval is luck, and a bad answer from good retrieval is a generation problem.

## Retrieval metrics

Use a labelled set of queries with known relevant passages.

| Metric | Measures | Read it as |
|---|---|---|
| Recall@k | Share of relevant passages found in the top k | Did the right context make it in? |
| Precision@k | Share of the top k that is relevant | How much noise did we send the model? |
| MRR | Rank of the first relevant result | How quickly is the right passage reached? |
| nDCG@k | Ranking quality with graded relevance | Are better passages ranked higher? |

Public benchmarks such as BEIR (Thakur et al., 2021) give a common baseline for comparing retrieval methods across datasets. Use them to compare methods, and use your own golden dataset to decide whether *your* system is ready.

## Generation metrics

| Check | Question |
|---|---|
| Faithfulness (groundedness) | Is every claim supported by the retrieved context? |
| Answer relevance | Does the answer address the question asked? |
| Citation validity | Do the citations point to passages that support the claim? |
| Abstention | Does the system say "I don't know" when the context lacks the answer? |

Citation validity and many format checks can be done with code. Faithfulness and relevance usually need a calibrated judge ([LLM-as-a-judge](07-llm-as-a-judge.md)).

## Why hybrid retrieval is worth testing

Dense (embedding) search finds passages by meaning. Lexical search such as BM25 finds exact terms, names and codes. Fusing the two result lists (for example with Reciprocal Rank Fusion) and then reranking often retrieves better context than either alone. Do not assume it: measure recall@k with and without each component on your data. [Recall](https://github.com/DTiapan/Recall) is an open-source RAG system that uses this design and documents its benchmarks and golden dataset.

## A practical evaluation plan

1. Build 50 or more real queries with the passages that answer them.
2. Measure retrieval alone: recall@k and MRR.
3. Measure generation given perfect context, to isolate model behaviour.
4. Measure the full pipeline end to end.
5. Add cases where the answer is not in the corpus, to test abstention.
6. Put thresholds in CI ([CI eval gates](12-ci-eval-gates.md)).

## Common mistakes

- Reporting only end-to-end answer quality, which hides where failures start.
- Testing only questions whose answers exist in the corpus.
- Tuning chunk size without re-measuring retrieval.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
