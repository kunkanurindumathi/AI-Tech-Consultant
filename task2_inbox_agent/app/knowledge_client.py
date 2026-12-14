import requests

KNOWLEDGE_API_URL = "http://127.0.0.1:8000/ask"


def get_knowledge_answer(question):

    response = requests.post(
        KNOWLEDGE_API_URL,
        json={"question": question},
        timeout=180
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":

    question = "How can I change my website logo?"

    result = get_knowledge_answer(question)

    print("Answer:")
    print(result["answer"])

    print("\nSources:")
    print(result["sources"])