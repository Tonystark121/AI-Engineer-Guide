from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

model = ChatOpenAI(model='gpt-3.5-turbo', temperature='0.7')

template = PromptTemplate(
    template='Write a blog on the given topic: {topic}',
    input_variables=['topic']
)

topic = input('Enter blog topic.')

prompt = template.format(topic=topic)

blog_description = model.invoke(prompt)

print('Generated blog. \n ', blog_description)