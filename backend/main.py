import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import uvicorn

# BACKEND_DIR = Path(__file__).resolve().parent
# if str(BACKEND_DIR) not in sys.path:
#     sys.path.insert(0, str(BACKEND_DIR))

from src.retrieval.vectorstore import run_ingest
from src.llm.rag_chain import answer_with_docs_async

app = FastAPI(title="RAG Application")

# Allow CORS for frontend (adjust origins as needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # update in production for security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class QuestionRequest(BaseModel):
    question: str
    category: str

@app.post("/ingest")
async def ingest_documents() -> JSONResponse:
    """Trigger the document ingestion pipeline and return ingestion stats."""
    try:
        result = await run_ingest()
        return JSONResponse(
            status_code=200,
            content={"message": "Ingestion completed successfully", "result": result},
        )
    except Exception as exc:
        return JSONResponse(
            status_code=500,
            content={"message": "Ingestion failed", "error": str(exc)},
        )


@app.post("/answer")
async def generate_answer(payload: QuestionRequest) -> JSONResponse:
    """Generate an answer from the retriever for the supplied question."""
    if not payload.question or not payload.question.strip():
        return JSONResponse(
            status_code=400,
            content={"message": "Question cannot be empty"},
        )
    try:
        start = time.perf_counter()
        #category="guides"
        answer, sources,contexts = await answer_with_docs_async(payload.question, payload.category)
        elapsed = time.perf_counter() - start
        print(f"⏱️ /answer execution took {elapsed:.2f} seconds")
        return JSONResponse(
            status_code=200,
            content={"answer": answer, "sources": sources,"contexts":contexts},
        )
    except Exception as exc:
        return JSONResponse(
            status_code=500,
            content={"message": "Answer generation failed", "error": str(exc)},
        )


if __name__=="__main__":
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)