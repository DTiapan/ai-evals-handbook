# How do you evaluate an AI agent?

**You evaluate an agent by checking what it did, not only what it said: whether the task was completed, whether it used the right tools with the right arguments, and whether the path it took was acceptable.** An agent's own summary of its work is not evidence.

## Four layers to measure

| Layer | Question | Typical check |
|---|---|---|
| Task completion | Did the user's goal get achieved? | Final state matches the expected state |
| Tool use | Right tool, right arguments, right order? | Compare the recorded tool calls against the expected calls |
| Trajectory | Was the path efficient and safe? | Step count, loops, forbidden actions |
| Answer quality | Is the final message correct and well-formed? | Rules first, then a judge ([LLM-as-a-judge](07-llm-as-a-judge.md)) |

## Failures that matter in production

- **Wrong tool or wrong arguments**, for example acting on another customer's record.
- **Silent side effects**, such as a database row that changed unnoticed.
- **Regressions after a prompt change**, where earlier cases still pass and a new one now leaks data.
- **Happy-path-only testing**, which never meets a downstream API that returns an error.

Reading the agent's self-report will not catch these. You need the HTTP response, the state change or the tool-call log.

## Black-box and white-box evaluation

- **Black-box:** call the agent's public endpoint and judge observable behaviour. It works on any agent and tests what users actually get.
- **White-box:** inspect traces and internal steps. It explains *why* a failure happened.

Use black-box tests for release decisions and traces for diagnosis. [AgentEval](https://github.com/DTiapan/AgentEval) is a black-box approach: it turns requirements and an agent URL into a frozen test suite and reports **PASS**, **FAIL** or **UNVERIFIABLE**.

## Why a third verdict matters

If a test cannot prove a requirement from observable evidence, the honest result is **unverifiable**, not pass. Collapsing "could not check" into "passed" is how teams ship unverified claims. Track the unverifiable count as a coverage gap to close.

## A minimal agent eval loop

1. Write requirements that can be tested.
2. Build cases for each ([golden dataset](04-golden-datasets.md)), including failure and adversarial cases.
3. Run the agent against an environment you can reset.
4. Record responses, tool calls and resulting state.
5. Grade with code where possible, with a calibrated judge where not.
6. Review failures ([error analysis](03-error-analysis.md)) and add regression cases.

## Common mistakes

- Evaluating only single turns when the product is multi-turn.
- Running tests against a shared environment whose state drifts between runs.
- Scoring the answer and ignoring the actions taken.

---
Part of the [AI Evals Handbook](../README.md) by [Ajas Bakran](https://github.com/DTiapan).
