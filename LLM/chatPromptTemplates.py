from langchain_core.prompts import ChatPromptTemplate


template = ChatPromptTemplate([
    ('system', 'You are an expert at domain {domain}'),
    ('human', 'Eplain the {topic} in domain')]
)

prompt = template.invoke({'domain': 'AI Expert', 'topic': "AI Bubble and its break"})

print(prompt)