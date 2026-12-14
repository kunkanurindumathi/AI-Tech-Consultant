
import os
import base64
import logging
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

from search_knowledge import search_knowledge


# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("ANTHROPIC_API_KEY")
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5-5")

client = Anthropic(api_key=API_KEY)


def generate_answer(question, image_data=None, image_media_type=None):

    # Search knowledge base
    search_question = question

    if image_data:
        search_question += (
            " Brilliant Directories screenshot visible settings "
            "page tabs menu logo images upload replace"
        )

    articles = search_knowledge(search_question)

    # Prepare documentation context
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

    # Prepare user content
    user_content = []

    # Add uploaded image if provided
    if image_data:

        encoded_image = base64.b64encode(
            image_data
        ).decode("utf-8")

        user_content.append({
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": image_media_type,
                "data": encoded_image
            }
        })

    # Add customer question and documentation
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
- If no relevant documentation is available, do not claim
  that a feature or procedure is officially supported.
- Clearly say when information cannot be confirmed.
- Answer using documentation only when no image is provided.
- Do not mention whether an image was attached.
- Provide a clear, simple and complete answer.
- Avoid unnecessary repetition.
- Include all important details.
- Do not end the answer in the middle of a sentence.
"""
    })

    # Generate AI response
    response = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        system=(
            "You are a helpful Brilliant Directories support assistant. "
            "Use the supplied documentation and image when available. "
            "Never invent features or instructions. "
            "Clearly state when information cannot be confirmed. "
            "Provide complete and accurate answers."
        ),
        messages=[
            {
                "role": "user",
                "content": user_content
            }
        ]
    )

    # Log response completion status
    logger.info(
        "AI response stop reason: %s",
        response.stop_reason
    )

    # Extract AI answer
    answer = "\n".join(
        block.text
        for block in response.content
        if block.type == "text"
    )

    if response.stop_reason == "max_tokens":
        logger.warning(
            "AI response reached the maximum token limit."
        )

    # Prepare source references
    sources = [
        {
            "title": article["title"],
            "url": article["url"]
        }
        for article in articles
    ]

    # Return response
    return {
        "answer": answer,
        "sources": sources
    }