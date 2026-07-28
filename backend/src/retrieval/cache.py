import os
from dotenv import load_dotenv
from src.retrieval.embeddings import embeddings
from langchain_core.globals import set_llm_cache
from langchain_redis import RedisSemanticCache

load_dotenv()

REDIS_URL=os.getenv("REDIS_URL")

set_llm_cache(
    RedisSemanticCache(
        redis_url=REDIS_URL,
        embeddings=embeddings,
        distance_threshold=0.98
    )
)