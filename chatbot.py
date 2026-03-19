import requests
import json
from pathlib import Path

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

BASE_DIR = Path(__file__).parent
PROMPTS_DIR = BASE_DIR / "prompts"
EVAL_DIR = BASE_DIR / "eval"
RESULTS_FILE = EVAL_DIR / "results.md"

ECOMMERCE_QUERIES = [
    "My discount code is not working at checkout.",
    "How do I track the shipping status of my recent order?",
    "I was charged twice for the same order. What should I do?",
    "The payment keeps failing even though my card works on other sites.",
    "How can I change the delivery address after placing an order?",
    "My order shows as delivered, but I never received the package.",
    "How do I cancel an order that I just placed by mistake?",
    "What is your return policy for sale or clearance items?",
    "How long does it take to receive a refund after I return a product?",
    "Can I exchange an item for a different size instead of returning it?",
    "The item I received is damaged. How do I request a replacement?",
    "I did not receive the confirmation email for my order.",
    "How can I update my saved payment method on my account?",
    "Why is my account locked, and how can I unlock it?",
    "Do you ship internationally, and what are the shipping charges?",
    "Can I combine multiple discount codes on a single order?",
    "How do I apply a gift card or store credit to my purchase?",
    "The product in the picture looks different from what I received.",
    "How can I change the email address associated with my account?",
    "I accidentally subscribed to your newsletter. How do I unsubscribe?"
]


def load_template(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise FileNotFoundError(f"Template file not found: {path}")


def query_ollama(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,  # full response at once
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        # Non-streaming /api/generate responses include the full text in `response`
        return (data.get("response") or "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."


def main() -> None:
    zero_shot_template = load_template(PROMPTS_DIR / "zero_shot_template.txt")
    one_shot_template = load_template(PROMPTS_DIR / "one_shot_template.txt")

    # Prepare header for markdown table (scores will be filled manually later)
    header = (
        "| Query # | Customer Query | Prompting Method | Response | "
        "Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n"
        "|--------:|---------------|------------------|----------|"
        "-----------------|------------------|-------------------|\n"
    )

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with RESULTS_FILE.open("w", encoding="utf-8") as f:
        f.write("# Evaluation Results\n\n")
        f.write(header)

        query_index = 1
        for query in ECOMMERCE_QUERIES:
            # Zero-Shot
            zero_prompt = zero_shot_template.replace("{query}", query)
            zero_response = query_ollama(zero_prompt)

            f.write(
                f"| {query_index} | {query} | Zero-Shot | "
                f"{zero_response.replace('|', '\\|').replace('\n', ' ')} | "
                " |  |  |\n"
            )

            # One-Shot
            one_prompt = one_shot_template.replace("{query}", query)
            one_response = query_ollama(one_prompt)

            f.write(
                f"| {query_index} | {query} | One-Shot | "
                f"{one_response.replace('|', '\\|').replace('\n', ' ')} | "
                " |  |  |\n"
            )

            query_index += 1


if __name__ == "__main__":
    main()
