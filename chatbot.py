import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    # 20 adapted e-commerce queries
    queries = [
        "How do I track my order?",
        "My discount code isn't working.",
        "Can I change my shipping address after placing an order?",
        "What is your return policy?",
        "When will my item be restocked?",
        "How do I cancel my order?",
        "I received the wrong item, what should I do?",
        "My package is marked as delivered but I haven't received it.",
        "Do you ship internationally?",
        "How can I apply for a refund?",
        "Which payment methods do you accept?",
        "Can I buy a gift card?",
        "The size I ordered doesn't fit, how do I exchange it?",
        "My account is locked, how do I reset my password?",
        "Is there a warranty on your products?",
        "How long does shipping usually take?",
        "Do you offer free shipping?",
        "I forgot to add an item to my cart, can I add it to my current order?",
        "Are my payment details secure on your site?",
        "Where can I find your physical store locations?"
    ]

    # Process prompts
    with open('prompts/zero_shot_template.txt', 'r') as f:
        zero_shot_template = f.read()
    
    with open('prompts/one_shot_template.txt', 'r') as f:
        one_shot_template = f.read()

    os.makedirs('eval', exist_ok=True)
    
    # Load existing scores if results.md exists
    existing_scores = {}
    if os.path.exists('eval/results.md'):
        try:
            with open('eval/results.md', 'r') as f:
                lines = f.readlines()
                for line in lines:
                    if line.startswith('|'):
                        parts = [p.strip() for p in line.split('|')]
                        if len(parts) >= 8 and parts[1].isdigit():
                            q_idx = int(parts[1])
                            method = parts[3]
                            scores = (parts[5], parts[6], parts[7])
                            if scores != ("", "", ""):
                                existing_scores[(q_idx, method)] = scores
        except Exception as e:
            print(f"Note: Could not load existing scores: {e}")

    with open('eval/results.md', 'w') as f:
        f.write("# Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---|---|---|---|---|---|---|\n")

        for i, query in enumerate(queries, 1):
            print(f"Processing query {i}/{len(queries)}...")
            
            for method, template in [("Zero-Shot", zero_shot_template), ("One-Shot", one_shot_template)]:
                prompt = template.replace("{query}", query)
                response = query_ollama(prompt)
                clean_resp = response.replace("\n", " ").replace("|", "\\|")
                
                # Retrieve existing scores or use placeholders
                s1, s2, s3 = existing_scores.get((i, method), (" ", " ", " "))
                f.write(f"| {i} | \"{query}\" | {method} | {clean_resp} | {s1} | {s2} | {s3} |\n")

    print("\nEvaluation complete. Results saved to eval/results.md")

if __name__ == "__main__":
    main()
