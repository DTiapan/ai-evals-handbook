# How do you know an eval score difference is real?

**Treat every eval score as an estimate with an error bar, and compare two systems on the same cases with a paired test.** A pass rate of 78% on 200 cases is a measurement of a sample, not a fact about the system. Without a standard error you cannot tell a real improvement from noise.

All numbers below are produced by [`examples/evalstats.py`](../examples/evalstats.py), which uses only the Python standard library.

## Why scores are noisy

Two sources of noise sit in every eval:

1. **Which questions you picked.** Your cases are a sample from all the cases that could exist.
2. **The model's own randomness.** Ask the same question twice and you may get different answers.

The formulas below follow Miller (2024), *Adding Error Bars to Evals*, which treats questions as draws from a larger population ([arXiv 2411.00640](https://arxiv.org/abs/2411.00640); [Anthropic's summary](https://www.anthropic.com/research/statistical-approach-to-model-evals)).

## Report a standard error and a confidence interval

For per-case scores `s_1 … s_n` with mean `s̄`:

- Standard error: `SE = sqrt( sample_variance / n )`
- For pass/fail scores this is `SE = sqrt( s̄ (1 − s̄) / n )`
- 95% confidence interval: `s̄ ± 1.96 × SE`

Example: system A passes 156 of 200 cases. `s̄ = 0.78`, `SE = 0.029`, 95% interval **0.72 to 0.84**. Report the case count next to every score.

### Small samples and scores near 0% or 100%

The simple interval collapses to zero width when every case passes, which falsely implies certainty. Use the **Wilson score interval** instead. With 20 passes out of 20, the Wilson 95% interval is **0.84 to 1.00**, not "1.00 exactly". With 0 failures in 50 cases, the upper bound on the true failure rate is about 7%. The Wilson interval is a standard, widely documented method ([overview](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)).

## Compare two systems on the same cases (paired)

Run both systems on **identical cases** and analyse the per-case differences, not two separate averages.

Example, 200 cases. A passes 156 and B passes 140. They agree on 156 cases and disagree on 44: A is right where B is wrong on 30, and B is right where A is wrong on 14.

| Method | Difference (A − B) | SE | 95% interval |
|---|---|---|---|
| Unpaired (two separate averages) | 0.080 | 0.044 | −0.006 to 0.166 |
| **Paired** (per-case differences) | 0.080 | 0.033 | **0.016 to 0.144** |

The unpaired interval includes zero, so it says "cannot tell". The paired interval excludes zero. Pairing removes the noise from question difficulty, because both systems face the same hard and easy cases. The gain depends on the two systems' scores being correlated across cases. Anthropic's post describes the paired approach as a free variance reduction.

### McNemar's exact test for pass/fail

For paired pass/fail results only the disagreements matter: `b` (A right, B wrong) and `c` (B right, A wrong). Under the null hypothesis of no difference, `b` follows a binomial distribution with probability 0.5 over `b + c` cases. With `b = 30` and `c = 14`, the exact two-sided p-value is **0.023**. The exact version is the traditional choice when `b + c` is small, under about 25 ([McNemar's test](https://en.wikipedia.org/wiki/McNemar%27s_test); [statsmodels](https://www.statsmodels.org/stable/generated/statsmodels.stats.contingency_tables.mcnemar.html)). It tests whether the systems differ, not by how much, so report the paired interval too.

## When your cases come in groups

If several cases share a source (questions about the same document, one question translated into many languages), they are not independent. Naive standard errors are then too small. Miller's clustered formula adds the within-group covariance, and the paper reports clustered standard errors that were over three times the naive ones on some reading-comprehension evals. Count clusters, not only cases, and use clustered errors when cases are related.

## Reduce answer-randomness noise

- **Resample.** Run each case `K` times and average per case. This shrinks the within-case variance by a factor of `K` but not the variance from case selection. Compute the standard error across the per-case means, not across all `K × n` runs.
- **Use token probabilities** when the system exposes them and there is no chain of thought.
- **Do not lower the temperature to look stable.** Miller shows this can move variance into the between-case term or add bias.

## Plan the sample size before you run

Decide the smallest difference `δ` you care about, then size the eval:

`n = (z_α/2 + z_β)² × ω² / δ²`

where `ω²` is the variance of the paired per-case difference, `z_α/2 = 1.96` for a 5% two-sided test, and `z_β = 0.84` for 80% power. Miller's worked example, with `ω² = 1/9` and `δ = 0.03`, needs **about 969 cases**. When models also have within-case randomness, add `σ²/K` terms for each model; see the paper. Small evals can only detect large differences. Say so rather than reading noise as a result.

## pass@k and pass^k for non-deterministic systems

| Metric | Meaning | As `k` grows | Use when |
|---|---|---|---|
| pass@k | At least one of `k` attempts succeeds | Rises | One success is enough (retries are acceptable) |
| pass^k | All `k` attempts succeed | Falls | Consistency matters (customer-facing agents) |

If each attempt succeeds with probability `p`, then pass@k = `1 − (1−p)^k` and pass^k = `p^k`. Anthropic's example: at `p = 0.75` and `k = 3`, pass^3 is 0.42 ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). The tau-bench paper introduced pass^k for agent reliability ([arXiv 2406.12045](https://arxiv.org/abs/2406.12045)).

From `n` runs with `c` successes, these estimators follow from sampling `k` runs without replacement:

- pass@k = `1 − C(n−c, k) / C(n, k)`
- pass^k = `C(c, k) / C(n, k)`

With `n = 5` and `c = 2`: pass@2 is 0.70 and pass^2 is 0.10, while both equal 0.40 at `k = 1`. The gap is the point. A system that "usually works" can still fail a consistency requirement. I derived and ran these two estimators here. I could not read the papers' equations directly, so check them against [Chen et al. 2021](https://arxiv.org/abs/2107.03374) and tau-bench before relying on them in a publication.

## Many comparisons, many false alarms

Compare 20 systems or 20 metrics and one will look significant by chance. The simplest guard is the Bonferroni correction: test each hypothesis at `α / m`, where `m` is the number of tests ([overview](https://en.wikipedia.org/wiki/Bonferroni_correction)). It is conservative. Decide the comparisons you care about before looking at results.

## Bootstrap intervals

For statistics with no simple formula, resample the cases with replacement many times and read the interval from the resampled results. SciPy's `scipy.stats.bootstrap` defaults to the BCa method with 9,999 resamples ([docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html)). Bootstrap intervals have no general finite-sample guarantee and can be too narrow with few cases. Prefer the formulas above for simple means and differences.

## Checklist

1. Report the case count and a 95% interval beside every score.
2. Compare systems on identical cases and report the paired difference.
3. Use Wilson intervals near 0% or 100%.
4. Account for clusters of related cases.
5. Run important cases several times; report pass^k if consistency matters.
6. Size the eval for the smallest difference you care about.
7. Correct for multiple comparisons, or fix the comparisons in advance.

## Common mistakes

- Reporting "78% vs 70%" with no interval.
- Comparing two averages when the systems ran on the same cases.
- Treating translations or passages from one source as independent cases.
- Calling a difference a win on an eval too small to detect it.
- Lowering the temperature to make results look steadier.

## Sources and last verified

Verified by reading on 2026-11-30: Miller (2024) HTML body and the Anthropic summary; Anthropic's agent-evals guide on pass@k and pass^k; the McNemar, Wilson, bootstrap and Bonferroni references linked above. Not read directly: the PDFs of Chen et al. (2021) and tau-bench, and the paper's appendices.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
