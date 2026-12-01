from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

template1 = PromptTemplate(
    template='Generate a linkedin post on given topic. \n {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Generate a tweet on given topic. {topic}',
    input_variables=['topic']
)

model = ChatAnthropic(model_name='claude-sonnet-3.5', temperature=1.5)

parser = StrOutputParser()

# chain = RunnableSequence(template1, model, parser, template2, model, parser)
chain = RunnableParallel({
    'linkedin' : RunnableSequence(template1, model, parser),
    'tweet': RunnableSequence(template2, model, parser),
})

parallel_chain = chain.invoke({'topic': 'AI Engineering'})
print(parallel_chain)