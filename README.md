# ReasonX – Autonomous LLM Reasoning & Evaluation Platform

**ReasonX** is a local-first AI reasoning and evaluation platform designed to experiment with, analyze, and evaluate the reasoning capabilities of Large Language Models (LLMs).

The project explores how AI models process problems, generate responses, and perform across different reasoning experiments. Rather than functioning as a conventional chatbot, ReasonX focuses on structured experimentation, reasoning evaluation, and understanding LLM behavior.

## Overview

Large Language Models can generate impressive responses, but evaluating how reliably they reason through different problems remains an important challenge.

ReasonX aims to address this by providing an experimental environment where LLM responses can be tested, recorded, and analyzed through structured experiments.

The platform emphasizes local execution, making it possible to experiment with AI models without depending entirely on external cloud-based APIs.

## Key Features

- **Local LLM Execution:** Run language models locally using Ollama.
- **Structured Experiments:** Execute and organize reasoning experiments.
- **Reasoning Evaluation:** Examine model responses across different tasks.
- **Experiment Logging:** Maintain structured records of experiment executions and outputs.
- **Reproducibility:** Store experiment configurations and results for comparison.
- **Privacy-Focused Architecture:** Support local model execution without requiring external AI APIs.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| LLM Runtime | Ollama |
| AI Model | Qwen3:8B |
| Experiment Execution | Python |
| Architecture | Local-first |

## Project Architecture

ReasonX follows an experimental architecture consisting of:

1. **Input Layer:** Receives problem statements and experiment configurations.
2. **Model Layer:** Interacts with locally hosted LLMs through Ollama.
3. **Experiment Runner:** Executes configured reasoning experiments.
4. **Evaluation Layer:** Examines generated responses and experiment outcomes.
5. **Logging Layer:** Stores execution details and experiment records.

## Getting Started

### Prerequisites

- Python 3.x
- Ollama
- Qwen3:8B model
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ReasonX.git
cd ReasonX
```

Install the required dependencies (refer to the project's dependency file).

Download the model using Ollama:

```bash
ollama pull qwen3:8b
```

Start Ollama and execute the experiment runner:

```bash
python run_experiment.py
```

*Note: Execution instructions may need adjustment depending on the final project structure and configuration.*

## Experimental Work

ReasonX includes an initial experimental implementation for testing local LLM reasoning.

An example experiment execution:

- Experiment ID: `EXP-31E89545B2`
- Model: `qwen3:8b`
- Experiment Type: `zero_shot`
- Log Reference: `LOG-001`
- Final Answer: `Carol`
- Recorded Latency: `23.88 seconds`

These results represent an initial experimental run, not a benchmark of overall model accuracy.

## Project Objectives

- Explore the reasoning capabilities of locally running LLMs.
- Develop a structured environment for AI reasoning experiments.
- Analyze model outputs and execution behavior.
- Improve the reproducibility of LLM experimentation.
- Explore approaches for evaluating the reliability of AI-generated responses.

## Future Scope

- Support for multiple local and open-source LLMs.
- Advanced reasoning evaluation techniques.
- Comparative model performance analysis.
- Automated experiment generation and execution.
- Improved reasoning verification and reflection mechanisms.

## Current Status

**Phase 1 – Initial Prototype**

The project currently focuses on establishing the core experiment execution and logging workflow. Additional reasoning and evaluation capabilities can be developed incrementally.

## Author

**Vedant Vasundekar**

B.Tech – Computer Science and Engineering  
Pimpri Chinchwad University

---

*ReasonX – Exploring, Experimenting, and Evaluating AI Reasoning.*
