# How do you do error analysis on an AI system?

**Error analysis means reading real failures, grouping them into named categories, counting them, and fixing the largest category first.** A score tells you that something failed. Error analysis tells you why, and what to do next.

## The process

1. **Collect failures.** Failed eval cases, production logs, user complaints, support tickets.
2. **Read them yourself.** Open-ended notes first. Do not start with a fixed category list, or you will see only what the list expects.
3. **Group the notes** into a small set of failure categories (a failure taxonomy). Merge until each category is distinct and describes one root cause.
4. **Label and count.** Label a sample of failures with the taxonomy and count each category.
5. **Rank by impact.** Frequency multiplied by severity. Fix the top one.
6. **Turn each fix into a test.** Every failure category should leave behind at least one regression case ([golden dataset](04-golden-datasets.md)).
7. **Repeat** every release. The taxonomy changes as the product changes.

## An example taxonomy for a retrieval-backed assistant

| Category | Symptom | Likely root cause | First fix to try |
|---|---|---|---|
| Missing context | Answer is confident but wrong | The right passage was never retrieved | Improve retrieval or chunking |
| Ignored context | The right passage was retrieved, answer contradicts it | Context buried or overloaded | Reorder, compress or trim context |
| Wrong tool | Action taken is not the one needed | Tool descriptions overlap | Clarify tool schemas |
| Bad arguments | Right tool, wrong inputs | Ambiguous user request | Add a clarification step |
| Format failure | Output cannot be parsed | Loose output instructions | Use structured outputs |
| Unsafe output | Policy or injection failure | Missing guardrail | Add input and output checks |

This table is an illustration. Build your own from your own failures.

## Trace failures to causes

A wrong final answer has many possible causes. Walk backwards through the trace: was the retrieved context correct, were tool results correct, did the model use them? Many apparent "model" failures turn out to be missing or messy context. Fixing context management is often cheaper and more effective than switching models.

## Common mistakes

- Starting with a generic metric list instead of reading outputs.
- A taxonomy so detailed that every failure is its own category.
- Fixing the failure you noticed last rather than the most common one.
- Not recording the fix as a test, so the failure returns.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
