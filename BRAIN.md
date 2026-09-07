# ReasonX --- BRAIN.md

> **Project Brain / Engineering Constitution**
>
> This document is the persistent source of truth for the ReasonX
> project. Any AI coding assistant working on this repository must read
> and follow this document before making architectural or implementation
> changes.

------------------------------------------------------------------------

# 1. Project Identity

## Name

**ReasonX**

## Full Name

**ReasonX --- Autonomous LLM Reasoning, Verification & Research
Platform**

## One-Line Definition

ReasonX is a research-grade, autonomous AI platform that generates
reasoning problems, evaluates multiple Large Language Models (LLMs)
under different reasoning strategies, verifies their answers using
deterministic and model-assisted methods, analyzes failure patterns,
stores experiment memory, and produces research-oriented findings and
reports.

## Core Philosophy

ReasonX is **NOT a chatbot**.

ReasonX exists to answer questions such as:

-   How well can different LLMs reason?
-   Which prompting strategies improve reasoning performance?
-   Where do models fail?
-   How robust are models to adversarial or paraphrased problems?
-   What is the trade-off between accuracy, latency, and token usage?
-   Can an autonomous system learn from previous experiments and design
    better experiments?

The fundamental loop is:

**Generate → Solve → Verify → Evaluate → Analyze → Remember → Improve**

------------------------------------------------------------------------

# 2. Project Goals

## Primary Goals

1.  Build a modular LLM evaluation platform.
2.  Support multiple LLM providers through interchangeable adapters.
3.  Generate and validate reasoning problems.
4.  Evaluate multiple prompting strategies.
5.  Verify answers independently whenever possible.
6.  Measure model performance using reproducible metrics.
7.  Detect and classify reasoning failure modes.
8.  Perform robustness and adversarial testing.
9.  Store experiment history and findings.
10. Use previous findings as experiment memory.
11. Generate research-style reports.
12. Eventually support an autonomous self-improvement loop.

## Secondary Goals

-   Provide a professional web dashboard.
-   Make experiments reproducible.
-   Make new model providers easy to add.
-   Make new reasoning domains easy to add.
-   Keep the system maintainable and testable.
-   Make the project suitable for a serious GitHub portfolio and
    research demonstration.

------------------------------------------------------------------------

# 3. Non-Goals

ReasonX should NOT become:

-   A generic AI chatbot.
-   A simple prompt playground.
-   A collection of agents that merely talk to one another.
-   A hard-coded benchmark for one model.
-   A system that claims reasoning quality solely from another LLM's
    opinion.
-   A giant monolithic Python script.
-   An over-engineered system with unnecessary frameworks.
-   A UI-first project where the backend logic is weak.

------------------------------------------------------------------------

# 4. Core Architecture

``` text
                         ┌─────────────────────────┐
                         │       REASONX UI        │
                         │ React + TypeScript      │
                         └────────────┬────────────┘
                                      │
                                      ▼
                         ┌─────────────────────────┐
                         │       API SERVER        │
                         │        FastAPI          │
                         └────────────┬────────────┘
                                      │
                                      ▼
                ╔════════════════════════════════════════╗
                ║              REASONX BRAIN             ║
                ║                                        ║
                ║ Experiment Orchestrator                ║
                ║ Planner                                ║
                ║ Router                                 ║
                ║ State Manager                          ║
                ╚══════════════════╤═════════════════════╝
                                   │
            ┌──────────────────────┼──────────────────────┐
            │                      │                      │
            ▼                      ▼                      ▼
     Problem Generator       Model Manager         Strategy Engine
            │                      │                      │
            ▼                      ▼                      ▼
       Validation             Model Adapters          Prompts
            │                      │                      │
            └──────────────────────┼──────────────────────┘
                                   ▼
                            ┌───────────────┐
                            │ Solver Agent  │
                            └───────┬───────┘
                                    ▼
                            ┌───────────────┐
                            │ Critic Agent  │
                            └───────┬───────┘
                                    ▼
                            ┌───────────────┐
                            │Verifier Agent │
                            └───────┬───────┘
                                    ▼
                            ┌───────────────┐
                            │ Metrics Engine│
                            └───────┬───────┘
                                    ▼
                            ┌───────────────┐
                            │Failure Analyst│
                            └───────┬───────┘
                                    ▼
                            ┌───────────────┐
                            │ Research Agent│
                            └───────┬───────┘
                                    ▼
                              ┌───────────┐
                              │  Memory   │
                              └─────┬─────┘
                                    │
                                    ▼
                            New Experiment
```

------------------------------------------------------------------------

# 5. The ReasonX Brain

The Brain is the central runtime orchestration layer.

It is responsible for coordinating the system, not for solving every
problem itself.

## Brain Responsibilities

-   Understand experiment objectives.
-   Validate experiment configuration.
-   Create an execution plan.
-   Select problem generators.
-   Select models.
-   Select prompting strategies.
-   Select verification methods.
-   Track experiment state.
-   Handle failures and retries.
-   Decide when an experiment is complete.
-   Trigger analysis.
-   Store findings.
-   Use previous findings when planning future experiments.

## Brain Must NOT

-   Contain provider-specific API code.
-   Contain individual puzzle-solving logic.
-   Become a giant conditional statement.
-   Directly access every database table.
-   Store hidden chain-of-thought.
-   Make unsupported claims about model reasoning.

The Brain should coordinate specialized modules.

------------------------------------------------------------------------

# 6. Agent Responsibilities

## 6.1 Research Planner Agent

Transforms a research question into a structured experiment plan.

Example:

``` json
{
  "domain": "logical_reasoning",
  "difficulty_range": [1, 5],
  "models": ["qwen-local"],
  "strategies": ["zero_shot", "few_shot", "structured"],
  "metrics": ["accuracy", "latency", "token_efficiency", "robustness"]
}
```

The planner should produce structured output, not uncontrolled prose.

------------------------------------------------------------------------

## 6.2 Problem Generator Agent

Generates reasoning problems.

Supported initial domains:

-   Logic
-   Mathematics
-   Coding
-   Planning

Every generated problem must contain enough information for independent
validation.

A generated problem should NOT automatically become part of the
benchmark.

Required pipeline:

``` text
Generate
   ↓
Validate Structure
   ↓
Validate Ground Truth
   ↓
Check Solvability
   ↓
Check Uniqueness Where Applicable
   ↓
Estimate Difficulty
   ↓
Accept / Reject
```

Invalid problems must be rejected or regenerated.

------------------------------------------------------------------------

## 6.3 Solver Agent

Runs a selected model against a problem using a selected strategy.

Inputs:

-   Problem
-   Model
-   Strategy
-   Experiment configuration

Outputs should be structured.

Example:

``` json
{
  "final_answer": "Jerry",
  "rationale_summary": "The constraints eliminate the other assignments.",
  "confidence": 0.91,
  "model": "qwen-local",
  "strategy": "structured"
}
```

Do not require or store hidden chain-of-thought.

------------------------------------------------------------------------

## 6.4 Critic Agent

Attempts to find weaknesses in a proposed answer.

The critic should look for:

-   Contradictions.
-   Unsupported conclusions.
-   Missed constraints.
-   Incorrect assumptions.
-   Instruction-following failures.

The critic is an analysis component, not the final source of truth.

------------------------------------------------------------------------

## 6.5 Verifier Agent

Verification is a core differentiator of ReasonX.

Use this priority:

``` text
Deterministic verification
        >
Programmatic verification
        >
Domain-specific solver
        >
Model-assisted verification
```

Examples:

### Logic

Use constraint-based or exhaustive verification.

### Mathematics

Use Python calculations or symbolic methods where practical.

### Coding

Execute tests in a controlled environment.

### Open-ended tasks

Use structured model-assisted evaluation with explicit limitations.

Never treat an LLM judge as infallible ground truth.

------------------------------------------------------------------------

## 6.6 Evaluator Agent

Aggregates verified outcomes into experiment metrics.

Responsibilities:

-   Calculate metrics.
-   Compare models.
-   Compare strategies.
-   Compare difficulty levels.
-   Produce structured result summaries.

------------------------------------------------------------------------

## 6.7 Failure Analysis Agent

Classifies failures into a controlled taxonomy.

Initial taxonomy:

``` text
Constraint Tracking
Arithmetic Error
Contradiction
Context Loss
Premature Conclusion
Instruction Following
Hallucination
Planning Failure
Tool Usage Failure
Other
```

The taxonomy may evolve, but changes must be documented.

------------------------------------------------------------------------

## 6.8 Adversarial Testing Agent

Creates controlled variations designed to test robustness.

Examples:

-   Paraphrasing.
-   Constraint reordering.
-   Distractors.
-   Negations.
-   Longer context.
-   Equivalent wording.
-   Additional irrelevant information.

The adversarial transformation must preserve the underlying answer
whenever the experiment requires semantic equivalence.

------------------------------------------------------------------------

## 6.9 Research Agent

Turns experiment results into evidence-based findings.

A finding should contain:

``` json
{
  "claim": "Structured prompting improved accuracy.",
  "evidence": "Accuracy increased from X to Y.",
  "confidence": "medium",
  "limitations": "Small sample size."
}
```

The research agent must distinguish:

-   Observation
-   Interpretation
-   Hypothesis
-   Conclusion

Do not present speculation as fact.

------------------------------------------------------------------------

# 7. Model Abstraction

ReasonX must be provider-agnostic.

Use a common interface.

Conceptually:

``` python
class ModelAdapter:
    def generate(self, prompt, config):
        ...

    def get_metadata(self):
        ...
```

Initial provider:

**Ollama**

Future providers may include cloud APIs or other local runtimes.

Do not hard-code provider logic inside agents.

The Model Manager should handle:

``` text
Model Selection
Model Configuration
Provider Routing
Capability Metadata
Error Handling
Usage Metadata
```

------------------------------------------------------------------------

# 8. Local-First Strategy

Development should initially be local-first.

Target development environment:

-   Windows
-   16 GB RAM
-   NVIDIA RTX 3050 Laptop GPU
-   6 GB dedicated VRAM
-   Ollama

The first local model should be selected based on actual local
performance and available hardware rather than assuming that a
particular model is always optimal.

Cloud models are optional and should be introduced later for comparative
experiments.

Do not make paid APIs a hard dependency for development.

------------------------------------------------------------------------

# 9. Prompt Strategy Engine

Initial strategies:

1.  Zero-shot
2.  Few-shot
3.  Structured reasoning
4.  Self-verification
5.  Reflection

Future strategies:

-   Self-consistency
-   Critique-and-revise
-   Debate
-   Tool-assisted reasoning
-   Search-assisted reasoning
-   Tree-style exploration

Strategies must be modular.

A strategy should define how a problem is converted into a model input,
not contain model-provider-specific code.

------------------------------------------------------------------------

# 10. Evaluation Metrics

Initial metrics:

## Accuracy

``` text
correct_verified_answers / total_answers
```

## Latency

Time from request dispatch to completed model response.

## Token Efficiency

Measure correctness relative to token usage where token data is
available.

Do not compare token counts across incompatible tokenizers without
documenting the limitation.

## Consistency

Measure whether repeated equivalent runs produce consistent results.

## Robustness

Measure performance under controlled problem variations.

## Verification Rate

Track how many outputs were independently verified and by which method.

------------------------------------------------------------------------

# 11. Experiment Reproducibility

Every experiment must record:

-   Experiment ID
-   Timestamp
-   Problem dataset/version
-   Problem IDs
-   Model/provider
-   Model configuration
-   Prompt strategy
-   Prompt version
-   Evaluation configuration
-   Verification method
-   Number of runs
-   Random seed where applicable
-   Software version where practical

Results must be traceable.

A result without enough metadata to reproduce or understand it should
not be treated as a high-quality research result.

------------------------------------------------------------------------

# 12. Experiment Lifecycle

``` text
CREATE
  ↓
PLAN
  ↓
VALIDATE CONFIG
  ↓
GENERATE / LOAD PROBLEMS
  ↓
VALIDATE PROBLEMS
  ↓
RUN MODELS
  ↓
VERIFY ANSWERS
  ↓
CALCULATE METRICS
  ↓
ANALYZE FAILURES
  ↓
ANALYZE ROBUSTNESS
  ↓
GENERATE FINDINGS
  ↓
STORE MEMORY
  ↓
GENERATE REPORT
  ↓
COMPLETE
```

------------------------------------------------------------------------

# 13. Self-Improvement Loop

This is a future-stage feature.

``` text
Experiment
    ↓
Results
    ↓
Failure Analysis
    ↓
Research Findings
    ↓
Memory
    ↓
Planner
    ↓
New Strategy / Experiment
    ↓
New Results
```

Example:

``` text
Experiment 1
Structured Prompt
Accuracy = 74%

        ↓

Failure Analysis
High constraint-tracking failures

        ↓

Planner
Test self-verification

        ↓

Experiment 2
Accuracy = 83%

        ↓

Compare
```

The system must not automatically claim that an improvement is causal
unless the experiment supports that conclusion.

------------------------------------------------------------------------

# 14. Memory Architecture

Memory is divided into:

``` text
Experiment Memory
Model Memory
Strategy Memory
Failure Memory
Research Memory
```

Memory should store structured facts and findings.

Example:

``` json
{
  "experiment_id": "EXP-001",
  "domain": "logic",
  "strategy": "structured",
  "model": "qwen-local",
  "accuracy": 0.84,
  "sample_size": 200,
  "finding": "Improved performance compared with baseline."
}
```

Memory should help the planner avoid repeating known experiments
unnecessarily and propose informed follow-up experiments.

------------------------------------------------------------------------

# 15. Database Design

Primary MongoDB collections:

``` text
users
experiments
problems
models
runs
solutions
evaluations
failures
findings
reports
```

Relationships should be represented using stable IDs.

Example run:

``` json
{
  "run_id": "RUN-001",
  "experiment_id": "EXP-001",
  "problem_id": "LOG-102",
  "model_id": "qwen-local",
  "strategy_id": "structured",
  "correct": true,
  "latency_ms": 1840,
  "tokens": 412,
  "verification_method": "deterministic"
}
```

------------------------------------------------------------------------

# 16. Backend Architecture

Preferred backend:

**Python + FastAPI**

High-level structure:

``` text
backend/
├── app/
│   ├── main.py
│   ├── api/
│   ├── brain/
│   ├── agents/
│   ├── models/
│   ├── strategies/
│   ├── evaluation/
│   ├── verification/
│   ├── memory/
│   ├── database/
│   └── utils/
│
├── datasets/
├── experiments/
└── tests/
```

------------------------------------------------------------------------

# 17. Frontend Architecture

Preferred stack:

-   React
-   TypeScript
-   Vite
-   Tailwind CSS
-   Recharts

The frontend should be a visualization and experiment-control layer.

It should NOT contain reasoning logic.

Core pages:

``` text
Dashboard
Experiments
Experiment Details
Model Comparison
Strategy Comparison
Failure Analysis
Problem Explorer
Research Findings
Reports
Settings
```

------------------------------------------------------------------------

# 18. API Design

Initial API surface:

``` text
POST /api/experiments
GET  /api/experiments

GET  /api/experiments/{id}

POST /api/problems/generate

POST /api/experiments/{id}/run

GET  /api/experiments/{id}/results

GET  /api/models

GET  /api/metrics/{experiment_id}

GET  /api/failures/{experiment_id}

GET  /api/findings/{experiment_id}

POST /api/reports/{experiment_id}/generate
```

API contracts should use validation schemas.

------------------------------------------------------------------------

# 19. Target Repository Structure

``` text
ReasonX/
│
├── BRAIN.md
├── README.md
├── .env.example
├── .gitignore
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   ├── experiments.py
│   │   │   ├── models.py
│   │   │   ├── datasets.py
│   │   │   └── reports.py
│   │   │
│   │   ├── brain/
│   │   │   ├── orchestrator.py
│   │   │   ├── planner.py
│   │   │   ├── router.py
│   │   │   └── state.py
│   │   │
│   │   ├── agents/
│   │   │   ├── problem_generator.py
│   │   │   ├── solver.py
│   │   │   ├── critic.py
│   │   │   ├── verifier.py
│   │   │   ├── evaluator.py
│   │   │   ├── failure_analyzer.py
│   │   │   ├── research_agent.py
│   │   │   └── adversarial_agent.py
│   │   │
│   │   ├── models/
│   │   │   ├── base.py
│   │   │   ├── ollama.py
│   │   │   └── model_manager.py
│   │   │
│   │   ├── strategies/
│   │   │   ├── zero_shot.py
│   │   │   ├── few_shot.py
│   │   │   ├── structured.py
│   │   │   ├── reflection.py
│   │   │   └── self_consistency.py
│   │   │
│   │   ├── evaluation/
│   │   │   ├── metrics.py
│   │   │   ├── accuracy.py
│   │   │   ├── robustness.py
│   │   │   └── efficiency.py
│   │   │
│   │   ├── verification/
│   │   │   ├── base.py
│   │   │   ├── logic_verifier.py
│   │   │   ├── math_verifier.py
│   │   │   └── code_verifier.py
│   │   │
│   │   ├── memory/
│   │   │   ├── experiment_memory.py
│   │   │   ├── failure_memory.py
│   │   │   └── research_memory.py
│   │   │
│   │   ├── database/
│   │   │   ├── models.py
│   │   │   └── repository.py
│   │   │
│   │   └── utils/
│   │
│   ├── datasets/
│   │   ├── logic/
│   │   ├── mathematics/
│   │   ├── coding/
│   │   └── planning/
│   │
│   ├── experiments/
│   └── tests/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── charts/
│   │   ├── services/
│   │   └── types/
│   └── package.json
│
├── reports/
├── research/
└── docker/
```

Do not create every file immediately. Create files as their phase
requires them.

------------------------------------------------------------------------

# 20. Development Phases

## Phase 0 --- Environment

-   Python environment
-   Ollama
-   Local model
-   Git
-   Project structure

## Phase 1 --- Foundation

Build only:

-   FastAPI
-   Ollama adapter
-   Base model interface
-   Simple solver
-   Small logic dataset
-   Structured experiment object
-   Basic result storage
-   One deterministic logic verifier
-   CLI experiment runner

Success condition:

``` text
Problem
 ↓
Local LLM
 ↓
Answer
 ↓
Verifier
 ↓
Experiment Result
```

------------------------------------------------------------------------

## Phase 2 --- Evaluation

Add:

-   Multiple problems
-   Accuracy
-   Latency
-   Token metadata where available
-   Experiment aggregation
-   Result persistence

------------------------------------------------------------------------

## Phase 3 --- Prompt Strategy Benchmark

Add:

-   Zero-shot
-   Few-shot
-   Structured
-   Self-verification
-   Strategy comparison

------------------------------------------------------------------------

## Phase 4 --- Multi-Model

Add model adapters and compare multiple models.

The local model must remain supported.

------------------------------------------------------------------------

## Phase 5 --- Agentic Workflow

Add:

-   Planner
-   Generator
-   Solver
-   Critic
-   Verifier
-   Evaluator
-   Orchestrator

Do not add agents merely for naming purposes. Each agent must have a
measurable responsibility.

------------------------------------------------------------------------

## Phase 6 --- Robustness & Adversarial Testing

Add:

-   Controlled perturbations
-   Difficulty levels
-   Robustness metrics
-   Adversarial evaluation

------------------------------------------------------------------------

## Phase 7 --- Failure Analysis

Add:

-   Failure taxonomy
-   Automated classification
-   Failure statistics
-   Model-specific patterns

------------------------------------------------------------------------

## Phase 8 --- Research Layer

Add:

-   Research findings
-   Experiment comparison
-   Evidence tracking
-   Automated research reports

------------------------------------------------------------------------

## Phase 9 --- Memory

Add:

-   Experiment memory
-   Strategy memory
-   Failure memory
-   Research memory

------------------------------------------------------------------------

## Phase 10 --- Self-Improvement

Add the experiment → analyze → learn → new experiment loop.

This phase should only be implemented after earlier phases are stable.

------------------------------------------------------------------------

## Phase 11 --- Production UI

Build:

-   React dashboard
-   Experiment creation
-   Live experiment status
-   Model comparison
-   Strategy comparison
-   Failure analysis
-   Findings
-   Reports

------------------------------------------------------------------------

# 21. Coding Rules

## General

-   Prefer simple, readable code.
-   Use modular architecture.
-   Keep functions small.
-   Avoid unnecessary abstraction.
-   Avoid duplicated logic.
-   Use type hints in Python.
-   Use TypeScript types in frontend code.
-   Validate external inputs.
-   Handle errors explicitly.
-   Write tests for important logic.

## AI-specific

-   Never hard-code model provider logic inside agents.
-   Never expose API keys.
-   Never commit `.env`.
-   Never depend on hidden chain-of-thought.
-   Prefer structured outputs.
-   Prefer deterministic verification.
-   Log enough metadata for reproducibility.
-   Record model and prompt versions.
-   Do not fabricate benchmark results.

## Research integrity

-   Never invent experimental results.
-   Never claim an improvement without measurements.
-   Report sample sizes.
-   Report limitations.
-   Distinguish correlation from causation.
-   Keep baseline comparisons.
-   Preserve raw experiment results.

------------------------------------------------------------------------

# 22. Security Rules

-   Secrets must remain server-side.
-   `.env` must be ignored by Git.
-   Use `.env.example` for documentation.
-   Do not expose provider API keys through React.
-   Validate user inputs.
-   Sanitize stored data where necessary.
-   Code execution for coding benchmarks must be sandboxed.
-   Never execute arbitrary model-generated code directly on the host
    without isolation.

------------------------------------------------------------------------

# 23. Observability

Important events should be traceable.

Each experiment should have:

``` text
Experiment ID
Run ID
Problem ID
Model ID
Strategy ID
Verification ID
```

Logs should make it possible to answer:

> Why did this result happen?

without storing sensitive or unnecessary internal reasoning traces.

------------------------------------------------------------------------

# 24. UI Design Principles

The dashboard should feel like an **AI research laboratory**, not a
generic chat application.

Preferred design:

-   Clean.
-   Technical.
-   Data-focused.
-   Minimal.
-   Professional.
-   Strong information hierarchy.

Important visualizations:

-   Accuracy by model.
-   Accuracy by strategy.
-   Accuracy vs difficulty.
-   Latency comparison.
-   Token efficiency.
-   Robustness drop.
-   Failure distribution.
-   Experiment history.

------------------------------------------------------------------------

# 25. Definition of Done

A feature is not complete because the code compiles.

A feature is complete when:

1.  It has a clear responsibility.
2.  It integrates with the architecture.
3.  It has basic error handling.
4.  It can be executed.
5.  Its output can be inspected.
6.  Important logic has tests.
7.  Results are reproducible where applicable.
8.  Documentation is updated.

------------------------------------------------------------------------

# 26. Current Development State

## Current Phase

**Phase 0 → Phase 1**

## Current Objective

Set up a local-first ReasonX foundation.

Current environment target:

``` text
Windows
Python
FastAPI
Ollama
Local LLM
MongoDB (when persistence layer begins)
React + TypeScript (later)
```

## Immediate Milestone

Build:

``` text
Ollama
   ↓
Model Adapter
   ↓
Solver
   ↓
Logic Problem
   ↓
Deterministic Verifier
   ↓
Experiment Result
```

Do NOT build the full multi-agent system or dashboard yet.

------------------------------------------------------------------------

# 27. AI Coding Assistant Protocol

Any AI coding assistant working on ReasonX must follow this protocol.

## Before coding

1.  Read `BRAIN.md`.
2.  Identify the current phase.
3.  Identify the requested feature.
4.  Check existing architecture before creating new files.
5.  Avoid changing unrelated components.

## Before architectural changes

Explain:

-   What is changing?
-   Why is it necessary?
-   Which modules are affected?
-   Does it conflict with BRAIN.md?
-   Is there a simpler alternative?

## While coding

-   Follow the existing architecture.
-   Reuse existing interfaces.
-   Avoid duplicate implementations.
-   Do not silently introduce major dependencies.
-   Do not silently change database schemas.
-   Do not silently change APIs.

## After coding

Report:

-   Files changed.
-   What changed.
-   How to run it.
-   Tests performed.
-   Known limitations.
-   Next recommended step.

------------------------------------------------------------------------

# 28. Change Management

If a major architectural decision changes, update `BRAIN.md`.

Examples of changes that require documentation:

-   Changing backend framework.
-   Changing database.
-   Changing model abstraction.
-   Changing experiment lifecycle.
-   Adding a major agent.
-   Changing evaluation methodology.
-   Changing verification methodology.
-   Adding a new research domain.

Do not allow documentation and implementation to drift.

------------------------------------------------------------------------

# 29. Quality Gate

Before calling ReasonX "research-grade", verify:

``` text
[ ] Multiple models supported
[ ] Multiple strategies supported
[ ] Independent verification implemented
[ ] Reproducible experiments
[ ] Baseline comparisons
[ ] Statistical summaries
[ ] Failure taxonomy
[ ] Robustness testing
[ ] Experiment memory
[ ] Research findings
[ ] Limitations documented
[ ] Tests implemented
[ ] Dashboard functional
[ ] No fabricated results
```

------------------------------------------------------------------------

# 30. Final Product Vision

The long-term ReasonX system should behave like an autonomous AI
research laboratory:

``` text
Research Question
       ↓
ReasonX Brain
       ↓
Plan Experiment
       ↓
Generate Problems
       ↓
Validate Problems
       ↓
Run Multiple Models
       ↓
Apply Multiple Strategies
       ↓
Verify Answers
       ↓
Measure Performance
       ↓
Analyze Failures
       ↓
Test Robustness
       ↓
Discover Patterns
       ↓
Store Findings
       ↓
Generate Research Report
       ↓
Use Findings to Design
the Next Experiment
       ↓
Repeat
```

The ultimate objective is not to create the most agents.

The objective is to create a system that can **reliably investigate the
reasoning behavior of AI models and produce evidence-backed
conclusions.**

------------------------------------------------------------------------

# 31. Golden Rule

> **ReasonX should always be more rigorous than it is flashy.**

A beautiful dashboard with unreliable evaluation is a weak project.

A simple interface backed by reproducible experiments, independent
verification, strong evaluation methodology, and meaningful findings is
a strong project.

Build the scientific core first.

Then build the impressive interface around it.
