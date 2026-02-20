import pandas as pd
from langchain_openai import ChatOpenAI
from rag.prompt_templates import analytics_prompt
from config import MODEL_NAME

llm = ChatOpenAI(model=MODEL_NAME)

def run_analytics(csv_file, query):
    df = pd.read_csv(csv_file)
    summary = df.describe(include="all").to_string()
    prompt = analytics_prompt(summary, query)
    response = llm.invoke(prompt)
    return response.content