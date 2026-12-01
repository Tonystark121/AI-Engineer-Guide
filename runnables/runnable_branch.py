# Runnable Branch is a control flow component in a langchain that allow you to conditionally route input data to different chains or runnables based on custom logic. If functions like if else  blocks for chains

# LangchainExpressionLanguage -> LCEL

from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import ( RunnableSequence, RunnablePassthrough, RunnableParallel, RunnableLambda, RunnableBranch)
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Create LLM
model = ChatAnthropic(
    model_name="claude-3-5-sonnet-20241022",
    temperature=1.4
)

# Create prompt templates
template1 = PromptTemplate(
    template="Generate a report on given topic.\n{topic}",
    input_variables=["topic"]
)

template2 = PromptTemplate(
    template="Summarize the given report.\n{report}",
    input_variables=["report"]
)

# create parser
parser = StrOutputParser()

chain1 = RunnableSequence(template1, model, parser)
# chain1 = contains a report string not dictionary.
# but chain2 expects a dictionary {report : topic}
# how it is being handled by runnable

parallel_chain = RunnableBranch(
    (lambda x: len(x.split()) > 300, RunnableSequence(template2, model, parser)),
    RunnablePassthrough()
)


final_chain = chain1 | parallel_chain

result = final_chain.invoke({"topic": 'Russia vs Ukarain'})

print(result)