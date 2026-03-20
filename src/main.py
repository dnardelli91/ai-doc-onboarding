"""
Main FastAPI application for AI Documentation & Onboarding.
"""
import json
from typing import Dict, Any, List, Optional
from pydantic import BaseModel

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .core import DocGenerator, QASystem, ChangeDetector

app = FastAPI(
    title="AI Documentation & Onboarding",
    description="AI-powered documentation generation and interactive Q&A",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
doc_gen = DocGenerator()
qa_system = QASystem()
change_detector = ChangeDetector()


# Request models
class GenerateDocsRequest(BaseModel):
    spec: Dict[str, Any]  # OpenAPI spec or code
    type: str = "openapi"  # or "python"


class AddDocumentRequest(BaseModel):
    doc_id: str
    content: str


class AskQuestionRequest(BaseModel):
    question: str
    doc_ids: List[str]


@app.get("/")
async def root():
    return {"name": "AI Documentation & Onboarding", "version": "0.1.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.post("/generate")
async def generate_docs(request: GenerateDocsRequest):
    """Generate documentation from spec or code."""
    try:
        if request.type == "openapi":
            docs = doc_gen.generate_from_openapi(request.spec)
        elif request.type == "python":
            # Would handle file upload
            docs = "# Python docs placeholder"
        else:
            raise HTTPException(status_code=400, detail="Unsupported type")
        
        return {"docs": docs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/documents")
async def add_document(request: AddDocumentRequest):
    """Add a document to the knowledge base."""
    qa_system.add_document(request.doc_id, request.content)
    return {"status": "added", "doc_id": request.doc_id}


@app.post("/ask")
async def ask_question(request: AskQuestionRequest):
    """Ask a question about the documentation."""
    try:
        result = qa_system.answer(request.question, request.doc_ids)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/changes/{owner}/{repo}")
async def check_changes(owner: str, repo: str, branch: str = "main"):
    """Check for code changes in a repository."""
    try:
        changes = change_detector.check_changes(owner, repo, branch)
        return {"changes": changes}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
