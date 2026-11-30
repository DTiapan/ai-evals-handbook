# How do you know an eval score difference is real?

**Don't trust small differences on small test sets. Run both systems on the same cases, look at which cases changed, and ask whether the change is bigger than luck.** You don't need advanced statistics for this. Three habits and one rule of thumb cover most situations.

## The 60-second version

1. **Use the same cases for both systems.** Then compare case by case, not average against average.
2. **Count the cases that flipped.** Cases that both systems pass or both fail tell you nothing about the difference.
3. **Expect noise on small sets.** A rule of thumb is below.

## Rule of thumb: how wide is the noise?

For pass/fail scores, a 95% error bar is **at most about ±1 divided by the square root of the number of cases**.

| Cases | Error bar on a pass rate |
|---|---|
| 100 | up to ±10 points |
| 400 | up to ±5 points |
| 1,000 | up to ±3 points |

So on 100 cases, 78% and 82% are indistinguishable. This is the single most useful fact in this chapter.

## A worked example in plain words

System A passes 156 of 200 cases (78%). System B passes 140 (70%). Is A really better?

Look only at the cases where they disagree. There are 44. In 30 of them A was right and B was wrong. In 14 it was the other way round.

If the two systems were equally good, each disagreement would be a coin flip. A split this lopsided (30 against 14), in either direction, happens only about 2% of the time by luck (exact two-sided p = 0.023). So A is probably better. This is McNemar's exact test, and it is just that coin-flip logic.

Now compare the lazy way. Treating the two pass rates as separate numbers gives a gap of 8 points with an error bar of roughly ±9 points, which includes zero, so you would say "can't tell". Comparing on the same cases is sharper because both systems face the same hard and easy cases.

## "20 out of 20" is not 100%

If every case passes, the true rate could still be lower. With 20 of 20 passing, a reasonable 95% range is about **84% to 100%**. With 0 failures in 50 cases, the true failure rate could be up to roughly 7%. Say "no failures in 50 cases", not "it never fails". (The method is the Wilson interval, listed below.)

## If it's non-deterministic, run it more than once

A system that passes a case once may fail it next time. Two simple measures:

- **pass@k:** did at least one of k tries succeed? Fine when retries are acceptable.
- **pass^k:** did all k tries succeed? Use this when users need consistency.

If each try succeeds 75% of the time, three tries in a row all succeed only 42% of the time (0.75 × 0.75 × 0.75). A system that "usually works" can still fail a consistency requirement ([Anthropic's agent-evals guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents); pass^k comes from [tau-bench](https://arxiv.org/abs/2406.12045)).

## Quick checklist

- [ ] Say how many cases you ran, next to every score.
- [ ] Compare systems on the same cases and count the flips.
- [ ] Don't call a gap smaller than the error bar a win.
- [ ] If consistency matters, run important cases several times.

## Going deeper (optional)

Everything above is enough to start. These are for when you need more rigour. Every number in this chapter comes from [`examples/evalstats.py`](../examples/evalstats.py), a short standard-library script.

| Topic | One line | Source |
|---|---|---|
| Standard error and 95% interval | For pass/fail: `SE = sqrt(p(1−p)/n)`, interval `p ± 1.96 × SE` | [Miller 2024](https://arxiv.org/abs/2411.00640) |
| Wilson interval | Safer than the simple interval near 0% or 100% and at small n | [Overview](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval) |
| Paired difference | Analyse per-case differences; for this example the interval is 0.016 to 0.144 versus −0.006 to 0.166 unpaired | [Miller 2024](https://arxiv.org/abs/2411.00640) |
| McNemar's exact test | Binomial test on the disagreements; traditional choice when they number under about 25 | [Overview](https://en.wikipedia.org/wiki/McNemar%27s_test) |
| Clustered errors | If cases share a source, naive errors are too small; clustered errors can be over 3x larger on some evals | [Miller 2024](https://arxiv.org/abs/2411.00640) |
| Sample-size planning | `n = (1.96 + 0.84)² × ω² / δ²`; Miller's example needs about 969 cases to detect a 3-point difference | [Miller 2024](https://arxiv.org/abs/2411.00640) |
| Multiple comparisons | Testing many things finds false wins; Bonferroni tests each at α divided by the number of tests | [Overview](https://en.wikipedia.org/wiki/Bonferroni_correction) |
| Bootstrap | Resample cases to get intervals for odd statistics; can be too narrow with few cases | [SciPy docs](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) |

The pass@k and pass^k estimators from `n` runs with `c` successes, derived here by sampling without replacement, are `1 − C(n−c,k)/C(n,k)` and `C(c,k)/C(n,k)`. I could not read the original papers' equations, so check them against [Chen et al. 2021](https://arxiv.org/abs/2107.03374) before citing.

## Common mistakes

- Reporting "78% vs 70%" with no case count or error bar.
- Comparing two averages when both systems ran on the same cases.
- Treating 20 translations of one question as 20 independent cases.
- Lowering the temperature to make results look steadier.

## Sources and last verified

Read directly on 2026-11-30: Miller (2024), HTML body; Anthropic's statistics post and agent-evals guide; the McNemar, Wilson, bootstrap and Bonferroni references. Not read directly: the Chen et al. and tau-bench PDFs, and the paper's appendices.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
