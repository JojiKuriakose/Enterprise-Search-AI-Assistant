import asyncio
import traceback
from typing import List

#from langchain_chroma import Chroma
from langchain_classic.docstore.document import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_postgres.v2.indexes import HNSWIndex, DistanceStrategy

from src.data.loader import _load_docs
from src.retrieval.embeddings import get_vector_store


async def _chunk(docs: List[Document]) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=120,
    )
    try:
        return await asyncio.to_thread(splitter.split_documents, docs)
    except Exception:
        print("INGEST ERROR: chunking failed")
        traceback.print_exc()
        raise

async def _create_index(store):
    index=HNSWIndex(
        name="hnsw_idx",
        distance_strategy=DistanceStrategy.COSINE_DISTANCE,
        m=16,
        ef_construction=64
    )
    await store.aapply_vector_index(index,concurrently=True)
    print("Index created successfully")


async def run_ingest() -> dict:
    docs = _load_docs()
    chunks = await _chunk(docs)
    store = await get_vector_store()
    await store.aadd_documents(chunks)
    await _create_index(store)
    return {"documents": len(docs), "chunks": len(chunks)}




