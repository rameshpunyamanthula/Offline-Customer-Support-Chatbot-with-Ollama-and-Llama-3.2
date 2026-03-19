# Offline Customer Support Chatbot with Ollama and Llama 3.2

This project implements an offline customer support chatbot for a fictional e‑commerce store called **Chic Boutique**, using the Llama 3.2 3B model served locally via Ollama. The goal is to evaluate how well a local LLM can handle common support queries while preserving data privacy and avoiding external APIs, and to compare zero-shot vs one-shot prompting.

## Features

- Runs entirely on your local machine using Ollama and Llama 3.2 3B.
- Processes 20 realistic e‑commerce customer queries (order tracking, payments, returns, account issues).
- Uses two prompt strategies:
  - **Zero-Shot**: role instructions only.
  - **One-Shot**: role instructions plus a single example Q&A.
- Logs all responses and manual evaluation scores in `eval/results.md`.
- Includes an analysis of model performance in `report.md`.

## Project Structure

- `chatbot.py` – main script that loads prompts, calls the Ollama API, and writes results.
- `prompts/zero_shot_template.txt` – zero-shot prompt template with role instructions.
- `prompts/one_shot_template.txt` – one-shot template with a single example answer.
- `eval/results.md` – markdown table with all queries, responses, and scores.
- `report.md` – final analysis comparing zero-shot and one-shot prompting.
- `setup.md` – detailed environment setup and run instructions.

## Setup and Usage

For full setup and run instructions, see [`setup.md`](./setup.md). In short:

1. Install Ollama and pull `llama3.2:3b`.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   ```bash
   pip install requests datasets

4. Run the evaluation:

   ```bash
   py chatbot.py
5. After the script finishes, open eval/results.md to inspect the generated responses and your manual scores.