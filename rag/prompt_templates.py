def support_prompt(context, query):
    return f"""
You are an AI customer support assistant.
Use the context to answer.

Context:
{context}

Customer Query:
{query}

Answer clearly and professionally.
"""

def sales_prompt(context, query):
    return f"""
You are a sales strategist.
Use context to generate a persuasive response.

Context:
{context}

Request:
{query}

Generate high-converting output.
"""

def ops_prompt(context, query):
    return f"""
You are a business operations consultant.

Context:
{context}

Task:
{query}

Provide structured workflow and improvement suggestions.
"""

def analytics_prompt(data_summary, query):
    return f"""
You are a business analyst.

Data:
{data_summary}

Question:
{query}

Provide actionable insights.
"""