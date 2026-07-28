import os,glob,traceback
from typing import List
from langchain_classic.docstore.document import Document
from langchain_community.document_loaders import UnstructuredMarkdownLoader,PyMuPDFLoader,UnstructuredWordDocumentLoader,TextLoader
from src.data.preprocess import clean

DATA_DIR = os.getenv("DATA_DIR")

def _load_docs(base: str = DATA_DIR) -> List[Document]:
    docs: List[Document] = []

    # recurse through all files under base
    for path in glob.glob(os.path.join(base, "**", "*"), recursive=True):
        if os.path.isdir(path) or os.path.basename(path).startswith("."):
            continue
        ext = os.path.splitext(path)[1].lower()

        relative_path=os.path.relpath(path,base)
        category=relative_path.split(os.sep)[0] if os.sep in relative_path else "general"

        try:
            loaded_docs=[]
            if ext == ".md":
                for d in UnstructuredMarkdownLoader(path).load():
                    clean(d.page_content)
                    loaded_docs.append(d)
            if ext == ".pdf":
                for d in PyMuPDFLoader(path).load():
                    clean(d.page_content)
                    loaded_docs.append(d)
            if ext == ".docx":
                for d in UnstructuredWordDocumentLoader(path).load():
                    clean(d.page_content)
                    loaded_docs.append(d)
            if ext == ".txt":
                for d in TextLoader(path, encoding="utf-8").load():
                    clean(d.page_content)
                    loaded_docs.append(d)

            for d in loaded_docs:
                d.metadata["category"]=category
                docs.append(d)
        except Exception:
            print(f"INGEST ERROR: failed to load {path}")
            traceback.print_exc()

    return docs

#doc=_load_docs(DATA_DIR)
#print(doc)











