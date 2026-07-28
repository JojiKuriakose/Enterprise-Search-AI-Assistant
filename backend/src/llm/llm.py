import os
from langchain_openai import AzureChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llModel=AzureChatOpenAI(
    azure_deployment=os.getenv("AZURE_OPENAI_MODEL"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
    )


#Test
#response = llm.invoke("What is LangChain?")
#print(response.content)