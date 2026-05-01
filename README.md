# Multi-Domain Support Triage Agent

This project is an automated AI support triage agent built for the HackerRank Orchestrate Challenge. It handles support tickets across three distinct ecosystems: **HackerRank**, **Claude (Anthropic)**, and **Visa**.

The agent uses a deterministic safety engine and an intelligent semantic mapping pipeline to classify tickets, route them appropriately (auto-reply vs. human escalation), and generate grounded responses based exclusively on the provided support corpus.

## Features

1. **Intelligent Triage Pipeline**
   - **Safety First:** Instantly flags prompt injection attempts (including cross-lingual attacks) and harmful intents (e.g., malware, file deletion).
   - **Corpus-Grounded Semantic Match:** Uses a weighted keyword algorithm to map tickets to specific product areas and support documentation.
   - **Confidence Scoring:** Assigns a `0-100%` confidence metric. Low confidence matches automatically escalate.
   - **Urgency Detection:** Flags urgent tickets for prioritized review.

2. **Dual Interfaces**
   - **CLI Mode:** Processes batch CSV files directly in the terminal, outputting formatted triage data and a final `output.csv`.
   - **Web UI (Nexus Triage):** A stunning, glassmorphism-inspired web dashboard built with Flask. Features a Single Ticket inspector with timeline animations and a Batch CSV processing tab.

## Getting Started

### Prerequisites
- Python 3.10+

### Installation
```bash
git clone https://github.com/abhi5515521c/triage.git
cd triage
pip install -r requirements.txt
```

### CLI Mode (Batch Processing)
To run the triage agent on a batch of tickets via the terminal:
```bash
python triage_agent.py support_tickets.csv output.csv
```
This reads the tickets, applies the triage logic, prints the rationale to the console, and generates the resulting `output.csv`.

### Web Dashboard
To launch the interactive "Nexus Triage" UI:
```bash
python app.py
```
Then navigate to `http://localhost:5000` in your browser.

## Output Schema
The generated CSV output strictly adheres to the required schema:
- `issue`: The original query text
- `subject`: The ticket subject (if provided)
- `company`: Auto-detected or provided (HackerRank, Claude, Visa, None)
- `response`: The grounded response or escalation message
- `product_area`: Extracted product category (e.g., `screen`, `billing`, `security`)
- `status`: `REPLIED` (safe to auto-answer) or `ESCALATED` (needs human review)
- `request_type`: `product_issue`, `bug`, or `invalid`
- `justification`: The reasoning behind the routing decision
- `confidence`: Match confidence percentage

## Architecture Highlights
* No external LLM API calls: Operates securely on local heuristic/semantic weighting for speed, consistency, and zero hallucination.
* Fallback logic: Vague issues, requests for non-supported platforms, or out-of-scope complaints are intelligently routed or rejected.
