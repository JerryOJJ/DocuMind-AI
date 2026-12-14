from fastapi import FastAPI

from backend.schemas import AskRequest

app = FastAPI()


@app.get("/health")
async def api_health():
    return {"status": "ok", "message": "DocuMind AI API is running"}


@app.post("/ask")
async def ask_question(request: AskRequest):
    return {
        "message": "Question received successfully",
        "question": request.question,
        "document_id": request.document_id,
    }
