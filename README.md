# Multi-Agent Complaint Analysis System

A Langraph-based multi-agent system for analyzing complaint text files using LLMs.

## Features
- Extract key fields from complaint text files using LLMs
- Build and validate structured dataframes
- Generate plots based on extracted data
- Answer questions about complaints using AI

## Installation

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Usage

1. Put your complaint text files in a directory (e.g., `data/complaints/`)
2. Run the analysis:

```bash
python main.py --data-dir data/complaints --question "What are the most common issues?"
```

## Project Structure

- `agents/` - Langraph agents for each task
- `tools/` - Shared utilities (file I/O, OpenAI helpers)
- `main.py` - CLI interface and demo
- `prompts/` - LLM prompt templates

## Agents

- Supervisor (Agent A): Orchestrates worker agents
- Extractor (Agent B): Extracts fields from text using LLMs
- DataFrameBuilder (Agent C): Creates structured dataframe
- SanityChecker (Agent D): Validates data quality
- Plotter (Agent E): Generates visualizations
- Responder (Agent G): Answers questions using LLMs


If you’re using the same venv:
.venv-uv/bin/pip install -r requirement.txt
Or standard pip:
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirement.txt