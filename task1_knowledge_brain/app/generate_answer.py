import os
import base64
import logging
from pathlib import Path
from anthropic import Anthropic
from dotenv import load_dotenv
from search_knowledge import search_knowledge
from expert_workflow import create_expert_task, search_expert_knowledge
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")
API_KEY = os.getenv("ANTHROPIC_API_KEY")
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")
client = Anthropic(api_key=API_KEY)
def generate_answer(question, image_data=None, image_media_type=None):
    search_question = question
    if image_data:
        search_question += (
            " Brilliant Directories screenshot visible settings "
            "page tabs menu logo images upload replace"
        )
    articles = search_knowledge(search_question)
    expert_matches = search_expert_knowledge(question)
    if not articles and expert_matches:
        return {
            "answer": expert_matches[0]["answer"],
            "sources": [],
            "expert_answer": True,
            "expert_task_created": False
        }
    expert_task = None
    if not articles:
        expert_task = create_expert_task(question)
    context = ""
    for article in articles:
        context += f"""
Title: {article['title']}
Source: {article['url']}
Content:
{article['content']}
-------------------------
"""
    if not articles:
        context = "No relevant documentation was found."
    user_content = []
    if image_data:
        encoded_image = base64.b64encode(image_data).decode("utf-8")
        user_content.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": image_media_type,
                "data": encoded_image
            }
        })
    user_content.append({
        "type": "text",
        "text": f"""
Customer question:
{question}
Available documentation:
{context}
Instructions:
- Analyze the uploaded image if one is provided.
- Use the documentation to explain Brilliant Directories features.
- Do not invent features or instructions.
- If no relevant documentation is available, clearly say that
  the answer cannot currently be confirmed.
- Do not claim that an unsupported feature is officially supported.
- Answer using documentation only when no image is provided.
- Do not mention whether an image was attached.
- Provide a clear, simple and complete answer.
- Avoid unnecessary repetition.
- Include all important details.
- Do not end the answer in the middle of a sentence.
"""
    })
    response = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        system=(
            "You are a helpful Brilliant Directories support assistant. "
            "Use supplied documentation and images when available. "
            "Never invent features or instructions. "
            "Clearly state when information cannot be confirmed. "
            "Provide complete and accurate answers."
        ),
        messages=[{"role": "user", "content": user_content}]
    )
    logger.info("AI response stop reason: %s", response.stop_reason)
    answer = "\n".join(
        block.text
        for block in response.content
        if block.type == "text"
    )
    if response.stop_reason == "max_tokens":
        logger.warning("AI response reached the maximum token limit.")
    sources = [
        {"title": article["title"], "url": article["url"]}
        for article in articles
    ]
    return {
        "answer": answer,
        "sources": sources,
        "expert_answer": False,
        "expert_task_created": expert_task is not None,
        "expert_task_id": expert_task["id"] if expert_task else None
    }
