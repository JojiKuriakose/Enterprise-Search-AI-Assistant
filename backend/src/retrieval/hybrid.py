import asyncio
import os
from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever

from src.data.loader import _load_docs
from src.retrieval.vectorstore import _chunk, get_vector_store


# def get_retriever() -> EnsembleRetriever:
#     return  _get_retriever()


async def _get_retriever(category) -> EnsembleRetriever:
    docs = _load_docs()
    chunks = await _chunk(docs)
    vectordb = await get_vector_store()

    bm25 = BM25Retriever.from_documents(chunks)
    bm25.k = int(5)

    search_kwargs={"k": int(os.getenv("RETRIEVAL_K"))}
    if category:
        search_kwargs["filter"]={"category":category}
    dense = vectordb.as_retriever(search_kwargs=search_kwargs)

    retriever = EnsembleRetriever(
        retrievers=[bm25, dense],
        weights=[0.4, 0.6],  # tune based on your data
    )

    return retriever



