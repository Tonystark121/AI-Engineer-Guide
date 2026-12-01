from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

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

chain = RunnableSequence(template1, model, parser, template2, model, parser)

print(chain.invoke({'topic': 'cricket'}))