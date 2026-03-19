# Offline Customer Support Chatbot with Ollama and Llama 3.2

## Introduction

- Goal: Evaluate a local LLM (Llama 3.2 3B via Ollama) for an e-commerce customer support chatbot.
- Compare zero-shot vs one-shot prompting for common support queries.

## Methodology

- Dataset inspiration: Ubuntu-style technical support queries, manually adapted to 20 e-commerce scenarios.
- Prompting:
  - Zero-shot: role instructions only, no examples.
  - One-shot: same instructions plus a single example Q&A about return policy.
- Scoring rubric:
  - Relevance (1–5): how well the response answers the question.
  - Coherence (1–5): grammatical correctness and clarity.
  - Helpfulness (1–5): usefulness and actionability.
- Procedure:
  - For each of the 20 queries, generate one Zero-Shot and one One-Shot response.
  - Log responses and manually score each criterion in `eval/results.md`.

## Results & Analysis

Based on the manual scoring of 20 queries, both zero-shot and one-shot prompting achieved consistently high Relevance and Coherence scores, typically between 4 and 5 across all examples. One-shot prompting provided a small but noticeable improvement in Helpfulness, especially for queries that required clearer next steps or policy explanations.

Overall, one-shot prompting tended to produce more structured and user-friendly answers, whereas zero-shot responses were occasionally more generic or cautious. For example, for the query about sale or clearance return policy (Query 8), the zero-shot response assumed a standard return policy and was scored lower for Relevance and Helpfulness, while the one-shot response clearly stated a final-sale policy with a perfect score. In contrast, for cancellation questions like Query 7, the zero-shot answer offered more flexible options and was judged more helpful than the stricter one-shot response.

These patterns suggest that one-shot prompting is particularly effective at shaping tone and completeness, but zero-shot prompting is already strong for straightforward, factual questions. The differences are most visible in edge cases involving store policies, where the one-shot example helps the model align better with the desired style and level of detail.

## Conclusion & Limitations

The experiment shows that a local LLM like Llama 3.2 3B, served through Ollama, is suitable for handling common e-commerce customer support queries such as tracking orders, dealing with payment issues, and explaining basic policies. Within this constrained FAQ-style scope, the model produced coherent, relevant, and generally helpful responses, with one-shot prompting providing a modest improvement in consistency and usefulness.

However, this approach has important limitations. The model has no access to real-time order or account data, so it can only offer generic guidance rather than personalized resolutions. It can also hallucinate or overstate specific store policies, which is risky for production use without grounding in authoritative documents. Running locally on CPU may introduce noticeable latency, and the 3B parameter size constrains its depth of domain knowledge. Future improvements could include integrating backend APIs for live data, retrieving policy text to ground responses, and experimenting with larger or alternative models and richer few-shot prompts to further improve reliability.

