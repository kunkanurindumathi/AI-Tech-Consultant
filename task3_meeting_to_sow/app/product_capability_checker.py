import requests


KNOWLEDGE_API_URL = "http://127.0.0.1:8000/ask"


def check_product_capability(requirements):

    results = []

    for requirement in requirements:

        question = (
            f"Does Brilliant Directories support {requirement}? "
            "Explain the available settings or features using "
            "the official documentation. If the documentation "
            "does not confirm this, say so clearly."
        )

        try:
            response = requests.post(
                KNOWLEDGE_API_URL,
                json={"question": question},
                timeout=180
            )

            response.raise_for_status()

            data = response.json()

            result = {
                "requirement": requirement,
                "answer": data.get("answer", ""),
                "sources": data.get("sources", []),
                "status": (
                    "documentation_found"
                    if data.get("sources")
                    else "needs_human_review"
                )
            }

        except requests.RequestException as error:

            result = {
                "requirement": requirement,
                "answer": str(error),
                "sources": [],
                "status": "api_error"
            }

        results.append(result)

    return results