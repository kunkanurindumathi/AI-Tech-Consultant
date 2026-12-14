import os
import sys
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic
ROOT = Path(__file__).resolve().parent
APP_DIR = ROOT / "task1_knowledge_brain" / "app"
sys.path.insert(0, str(APP_DIR))
from search_knowledge import search_knowledge
load_dotenv(ROOT / ".env")
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODELS = {
    "Claude Sonnet 5.5": {
        "id": "claude-sonnet-5-5",
        "input_price": 2.00,
        "output_price": 10.00
    },
    "Claude Haiku 5.5": {
        "id": "claude-haiku-5-5",
        "input_price": 0.10,
        "output_price": 0.50
    }
}
QUESTIONS = [
    "How can I change my website logo?",
    "How can I create a membership plan?",
    "How can I customize the mobile design of my website?"
]
SYSTEM_PROMPT = (
    "You are a helpful Brilliant Directories support assistant. "
    "Use only the supplied documentation. Never invent features "
    "or instructions. If the documentation does not confirm an answer, "
    "clearly say that the information cannot be confirmed."
)
results = []
for question in QUESTIONS:
    print("\n" + "=" * 75)
    print("QUESTION:", question)
    articles = search_knowledge(question)
    context = ""
    for article in articles:
        context += (
            f"\nTitle: {article['title']}\n"
            f"Source: {article['url']}\n"
            f"Content: {article['content']}\n"
            "-------------------------\n"
        )
    if not articles:
        context = "No relevant documentation was found."
    user_prompt = (
        f"Customer question:\n{question}\n\n"
        f"Available documentation:\n{context}\n\n"
        "Give a clear and complete support answer. "
        "Do not invent unsupported information."
    )
    for name, config in MODELS.items():
        print(f"\nRunning {name}...")
        try:
            start = time.perf_counter()
            response = client.messages.create(
                model=config["id"],
                max_tokens=1000,
                system=SYSTEM_PROMPT,
                messages=[
                    {"role": "user", "content": user_prompt}
                ]
            )
            elapsed = time.perf_counter() - start
            answer = "\n".join(
                block.text
                for block in response.content
                if block.type == "text"
            )
            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens
            cost = (
                input_tokens * config["input_price"]
                + output_tokens * config["output_price"]
            ) / 1_000_000
            result = {
                "question": question,
                "model": name,
                "model_id": config["id"],
                "answer": answer,
                "sources": [
                    {
                        "title": article["title"],
                        "url": article["url"]
                    }
                    for article in articles
                ],
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "response_time_seconds": round(elapsed, 3),
                "estimated_cost_usd": round(cost, 8),
                "stop_reason": response.stop_reason,
                "status": "success"
            }
            results.append(result)
            print("Response time:", round(elapsed, 3), "seconds")
            print("Input tokens:", input_tokens)
            print("Output tokens:", output_tokens)
            print("Estimated cost: $", format(cost, ".8f"))
            print("Answer:\n", answer)
        except Exception as error:
            print("ERROR:", str(error))
            results.append({
                "question": question,
                "model": name,
                "model_id": config["id"],
                "status": "error",
                "error": str(error)
            })
output_file = ROOT / "model_comparison_results.json"
with open(output_file, "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)
print("\nComparison finished.")
print("Results saved to:", output_file)
print("Successful API calls:", sum(
    1 for item in results if item["status"] == "success"
))
print("Total API calls:", len(results))
