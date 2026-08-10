# AI Evals Handbook

**A practical, evidence-driven handbook for evaluating AI agents and LLM systems.**

This handbook is being built alongside hands-on experiments in **AI agent evaluation, reliability, safety, and production AI systems**.

The goal is simple:

> **Build → Evaluate → Break → Learn → Document**

Rather than collecting definitions, this handbook will progressively document evaluation techniques, experiments, failure modes, benchmarks, and engineering lessons that are useful when building reliable AI systems.

## What this handbook covers

- LLM / AI Agent Evaluation
- Evaluation Datasets & Golden Datasets
- Evaluation Harnesses
- Task Completion & End-to-End Evaluation
- Tool-calling & Argument Correctness
- Trajectory Evaluation
- Planning & Reasoning Evaluation
- LLM-as-a-Judge & Agent-as-a-Judge
- Rubric-based Scoring & Judge Calibration
- Regression Testing & Release Validation
- Error Analysis & Failure Taxonomy
- Safety Evals & Red Teaming
- Prompt Injection & Adversarial Testing
- Observability, Tracing & Monitoring
- CI/CD & Continuous Evaluation
- Production Readiness & Reliability
- Evaluation Frameworks & Benchmarks

## Principles

### 1. Evidence over opinions

Claims should be supported by experiments, benchmarks, implementation results, or clearly identified external evidence.

### 2. Evaluate the system, not just the final answer

For agentic systems, evaluation should consider the trajectory, tool usage, planning, task completion, safety, and operational behavior—not only the final response.

### 3. Failure analysis is first-class

A useful evaluation should help answer **why** a system failed, not simply produce a score.

### 4. Reproducibility matters

Datasets, evaluation criteria, configurations, and methodology should be documented well enough for experiments to be repeated.

### 5. Production changes the problem

Latency, cost, observability, regression risk, safety, reliability, and release validation matter alongside model quality.

## Building in public

The handbook will evolve from real engineering work and experiments rather than being written as a complete reference upfront.

As new experiments are completed, their methodologies, results, failures, and lessons will become part of this handbook.

## Related

- **AI Agents Handbook:** https://github.com/DTiapan/ai-agents-handbook
- **GitHub:** https://github.com/DTiapan
- **LinkedIn:** https://linkedin.com/in/ajasbakran
- **Grow with AI:** https://growithai.substack.com/
