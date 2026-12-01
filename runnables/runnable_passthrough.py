from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough

load_dotenv()

template1 = PromptTemplate(
    template='Generate a joke on given topic. \n {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Explain the given joke. \n {joke}',
    input_variables=['joke']
)

model = ChatAnthropic(model_name='claude-sonnet-3.5', temperature=1.5)

parser = StrOutputParser()

chain1 = RunnableSequence(template1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(chain1),
    'explanation': RunnableSequence(template2, model, parser)
})

final_chain = RunnableSequence(chain1, parallel_chain)

result = final_chain.invoke({'topic': 'cricket'})

print(result)