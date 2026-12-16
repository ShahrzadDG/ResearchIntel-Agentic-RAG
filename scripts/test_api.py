from researchintel.config import Settings
from researchintel.models import make_llm
from langchain_core.messages import SystemMessage, HumanMessage

if __name__ == "__main__":
    response = make_llm(Settings.from_env()).invoke([SystemMessage(content="Answer in one sentence."), HumanMessage(content="What is RAG?")])
    print(response.content)
    print(response.usage_metadata)
