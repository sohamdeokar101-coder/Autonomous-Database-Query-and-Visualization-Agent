# 🤖 Autonomous Database Query & Visualization Agent

[![CI](https://github.com/sohamdeokar101-coder/Autonomous-Database-Query-and-Visualization-Agent/actions/workflows/ci.yml/badge.svg)](https://github.com/sohamdeokar101-coder/Autonomous-Database-Query-and-Visualization-Agent/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


[![Standard Readme Compliant](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-blue.svg?style=flat-square)](https://www.python.org/downloads/)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.1+-orange.svg?style=flat-square)](https://github.com/langchain-ai/langgraph)
[![DuckDB](https://img.shields.io/badge/DuckDB-0.10+-yellow.svg?style=flat-square)](https://duckdb.org/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18+-blueviolet.svg?style=flat-square)](https://plotly.com/python/)
[![PyTest](https://img.shields.io/badge/PyTest-Passed-brightgreen.svg?style=flat-square)](https://docs.pytest.org/)

An autonomous **ReAct (Reasoning + Acting) Agent** framework built with **LangGraph**, **LangChain**, **DuckDB**, and **Plotly**. The system accepts natural language business questions, translates them into valid SQL queries, executes them against an analytical database, self-corrects autonomously upon runtime errors, and dynamically renders professional multi-chart light-themed executive dashboards.

---

## Table of Contents

- [Background](#background)
- [Architecture](#architecture)
- [Install](#install)
- [Usage](#usage)
- [Generator & Execution Output](#generator--execution-output)
---

## Background

Translating natural language questions into database queries traditionally requires brittle regex wrappers or custom parsers. In production environments, queries frequently fail due to schema mismatches, syntax typos, or missing table joins.

This project implements an operationalized **Autonomous Text-to-SQL & Chart Agent**:
- **DuckDB Analytical Store:** Embedded columnar database pre-seeded with German retail e-commerce transactional logs (`product_sales`).
- **Autonomous Self-Correction Loop:** If a generated SQL query throws a database execution exception, the exact error message is fed back into the LLM context to re-attempt and fix the query autonomously.
- **Multi-Chart Executive Dashboards:** Dynamically generates a clean, professional 2x2 subplot layout (Bar Chart, Proportional Pie Chart, Trend Line Trajectory, and Data Summary Table) rendered on a crisp white canvas background (`outputs/dashboard.html`).
- **Rich Terminal UI:** Displays structured execution steps, generated SQL queries, and formatted data tables directly in the console.

---

## Architecture

```text
 ┌───────────────────────────────────────────────────────────────┐
 │               LangGraph State Execution Engine                │
 │                                                               │
 │ ┌──────────────┐     State      ┌─────────────┐    State      │
 │ │  User Prompt │ ─────────────► │  LLM Agent  │ ───────────┐  │
 │ └──────────────┘                └─────────────┘            │  │
 └────────┼───────────────────────────────────────────────────┼──┘
          │                                                   ▼
          ▼                                           ┌──────────────┐
  [ DuckDB Database ]  ◄── (Auto-Correction) ───┤ SQL Executor │
          │                                           └──────┬───────┘
          ▼                                                  │
[ Multi-Chart Plotly Dashboard (.html) ] ◄───────────────────┘


Usage
1. Configure Environment (.env):
Ensure your .env file points to your local Ollama endpoint:
Code snippet
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_MODEL=qwen3-vl:4b


2. Run Master Agent Pipeline:
Execute the main script, initialize the database, and type your natural language analytical question when prompted:
python main.py

3. Run Automated Unit Tests:
Verify database connections and SQL execution tooling with PyTest:
python -m pytest


Generator & Execution Output:
Executing python main.py prompts the user, runs the self-correcting agent loop, prints tabular output, and compiles an executive HTML dashboard:
Terminal Execution Output:
╭───────────────────────────────────────────────────────╮
│ 🤖 Autonomous Database Query & Visualization Agent    │
│ Powered by LangGraph + DuckDB + Plotly + Local Ollama │
╰───────────────────────────────────────────────────────╯

Enter your analytical question (What is the total revenue by product category?): What is the total revenue by product category?

🚀 Processing natural language query: 'What is the total revenue by product category?'

╭─────────────── 🛠️ Generated DuckDB SQL Query ────────────────╮
│ SELECT category, SUM(revenue_eur) AS total_revenue FROM       │
│ product_sales GROUP BY category                               │
╰───────────────────────────────────────────────────────────────┘
      📊 SQL QUERY RESULTS     
┏━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Category   ┃ Total Revenue ┃
┡━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ Software   │ 4500.0        │
│ Apparel    │ 450.0         │
│ Appliances │ 4299.0        │
└────────────┴───────────────┘

✅ Dynamic Plotly Chart generated at: outputs/dashboard.html

Generated Dashboard Artifact
File Location: outputs/dashboard.html
Layout: 2x2 Light-Themed Professional Subplots (Bar Chart, Proportional Distribution, Trend Trajectory, and Data Summary Overview Table) with a clean white canvas background.

---

## 🧪 Development

```bash
cp .env.example .env   # then fill in your local settings (never commit .env)
pip install ruff pytest
ruff check .      # lint
ruff format .     # auto-format
pytest            # run the test suite
```

Every push and pull request runs the same checks in GitHub Actions (`.github/workflows/ci.yml`).

## 📄 License

Released under the [MIT License](LICENSE).
