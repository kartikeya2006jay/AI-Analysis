from langchain_openai import ChatOpenAI
from rag.retriever import retrieve
from rag.prompt_templates import support_prompt
from config import MODEL_NAME

llm = ChatOpenAI(model=MODEL_NAME)

def run_support(query):
    docs = retrieve(query)
    context = "\n\n".join([d.page_content for d in docs])
    prompt = support_prompt(context, query)
    response = llm.invoke(prompt)
    return response.content