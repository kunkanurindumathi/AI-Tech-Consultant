import logging
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel
from generate_answer import generate_answer
from expert_workflow import (
    create_expert_task,
    get_expert_tasks,
    answer_expert_task
)
app = FastAPI(title="AI Tech Consultant - Knowledge Brain")
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
class QuestionRequest(BaseModel):
    question: str
class ExpertTaskRequest(BaseModel):
    question: str
class ExpertAnswerRequest(BaseModel):
    answer: str
@app.get("/")
def home():
    return {"message": "Knowledge Brain is running!"}
@app.get("/health")
def health_check():
    return {"status": "healthy"}
@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        return generate_answer(request.question)
    except Exception:
        logger.exception("Error while processing text question")
        raise HTTPException(
            status_code=500,
            detail="Unable to process your question. Please try again later."
        )
@app.post("/ask-with-image")
async def ask_with_image(
    question: str = Form(...),
    image: UploadFile = File(...)
):
    allowed_types = ["image/jpeg", "image/png", "image/webp"]
    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG, PNG and WEBP images are supported."
        )
    image_data = await image.read()
    if not image_data:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty."
        )
    if len(image_data) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Image size must be 5 MB or less."
        )
    try:
        return generate_answer(
            question,
            image_data,
            image.content_type
        )
    except Exception:
        logger.exception("Error while processing image question")
        raise HTTPException(
            status_code=500,
            detail="Unable to process the image question. Please try again later."
        )
@app.post("/expert-tasks")
def create_task(request: ExpertTaskRequest):
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )
    return create_expert_task(request.question)
@app.get("/expert-tasks")
def list_tasks():
    return get_expert_tasks()
@app.post("/expert-tasks/{task_id}/answer")
def submit_expert_answer(
    task_id: str,
    request: ExpertAnswerRequest
):
    if not request.answer.strip():
        raise HTTPException(
            status_code=400,
            detail="Answer cannot be empty."
        )
    task = answer_expert_task(task_id, request.answer)
    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Expert task not found."
        )
    return task
