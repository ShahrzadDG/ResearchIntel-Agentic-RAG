from langchain_openai import ChatOpenAI, OpenAIEmbeddings

def make_llm(settings):
    return ChatOpenAI(model=settings.model, temperature=0, timeout=90,
                      max_retries=2, max_tokens=1800)

def make_embeddings(settings):
	return OpenAIEmbeddings(model="text-embedding-3-small")

