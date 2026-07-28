import asyncio
from typing import List, Tuple
import os
from langchain_classic.docstore.document import Document
from langchain_cohere import CohereRerank
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_classic.retrievers import ContextualCompressionRetriever

from src.llm.llm import llModel
from src.retrieval.hybrid import _get_retriever
from src.data.pii import validate_query


SYSTEM = """You are a grounded company knowledge assistant.
Always base answers strictly on the provided context.
If the answer isn't present, reply with "I don't know."
Respond concisely and clearly.
"""

PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("user",
     "Context:\n{context}\n\n"
     "Question:\n{input}\n\n"
     "Rule: Prefer the most recent policy by effective date."
    )
])


async def _build_chain(category : str=None):
    base_retriever = await _get_retriever(category)
    compressor=CohereRerank(
        top_n=3,
        model="rerank-v4.0-fast",
        cohere_api_key=os.getenv("CO_API_KEY")
    )
    retriever=ContextualCompressionRetriever(
        base_retriever=base_retriever,
        base_compressor=compressor
    )
    llm = llModel
    doc_chain=create_stuff_documents_chain(llm,PROMPT)
    rag_chain=create_retrieval_chain(retriever,doc_chain)

    return rag_chain


async def answer_with_docs_async(question: str, category: str)->Tuple[str,List[str],List[str]]:
    chain=await _build_chain(category)
    qst=validate_query(question)
    result=await chain.ainvoke({"input": qst})
    answer=result["answer"]

    sources=[]
    docs: List[Document] = result["context"]
    unique_sources={d.metadata.get("source") for d in docs}
    sources=sorted(unique_sources)

    contexts=[]
    for d in docs:
        contexts.append(d.page_content)

    return answer, sources,contexts

