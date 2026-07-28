import os,asyncio,requests,json
from pydantic import BaseModel
from ragas import experiment
from ragas.llms import llm_factory
from ragas.embeddings.base import embedding_factory
from ragas.metrics.collections import Faithfulness, AnswerRelevancy, ContextPrecision, ContextRecall
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY"),
)
llm = llm_factory("gemini-3.5-flash", provider="google", client=client)

embedding = embedding_factory("google", model="gemini-embedding-2", client=client)

# Define experiment result structure
class ExperimentResult(BaseModel):
    faithfulness: float
    answer_relevancy: float
    context_precision:float
    context_recall:float

def load_jsonl(path):
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def print_eval_res(eval_result):
    scores = eval_result.scores
    eval_str = ' | Q | '
    for k in scores[0].keys():
        eval_str = eval_str + str(k) + ' | '
    print(eval_str)
    for i, score in enumerate(scores):
        eval_str = ' | ' + str(i + 1) + ' | '
        for k in score.keys():
            eval_str = eval_str + str(score[k]) + ' | '
        print(eval_str)
    res = eval_result.to_pandas()
    means = res.mean(numeric_only=True).to_dict()
    print("\n📈 Averages:")
    for k, v in means.items():
        print(f"- {k}: {v:.3f}")

@experiment(ExperimentResult)
async def evaluate_rag_system():
    test_path="E:\\AIEngg HandsOn\\RAG\\Medical Triage Assistant\\seed\\qna_test.json"
    test_data = load_jsonl(test_path)
    results = []
  
    for item in test_data:
        question = item["question"]
        reference_answer = item["answer"]
        url = 'http://localhost:8000/answer'
        myobj = {'question': question}
        res = requests.post(url, json = myobj).json()
        answer, contexts = res['answer'], res['contexts']


        faithfulness=Faithfulness(llm=llm)
        answer_relevancy=AnswerRelevancy(llm=llm,embeddings=embedding)
        context_precision=ContextPrecision(llm=llm)
        context_recall=ContextRecall(llm=llm)

        faith_result = await faithfulness.ascore(
            user_input=question,
            response=answer,
            retrieved_contexts=contexts
        )

        relevancy_result = await answer_relevancy.ascore(
            user_input=question,
            response=answer
        )

        precision_result = await context_precision.ascore(
            user_input=question,
            reference=reference_answer,
            retrieved_contexts=contexts
        )

        recall_result = await context_recall.ascore(
            user_input=question,
            retrieved_contexts=contexts,
            reference=reference_answer
        )

        results.append(ExperimentResult(
            faithfulness=faith_result.value,
            answer_relevancy=relevancy_result.value,
            context_precision=precision_result.value,
            context_recall=recall_result.value
        ))

    print(results)
    
    

      

if __name__ == "__main__":
    asyncio.run(evaluate_rag_system())   
    
    
