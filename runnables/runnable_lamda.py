# RunnableLamda is a runnable primitive that allow us to apply custom python functions within an AI Pipleline.
# It act as a middleware between different AI components, enabling preprocessing transformation, API calls, filtering, & post processing in a Langchain workflow.


from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import ( RunnableSequence, RunnablePassthrough, RunnableParallel, RunnableLambda)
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
    template="Generate a joke on given topic.\n{topic}",
    input_variables=["topic"]
)

template2 = PromptTemplate(
    template="Generate an explanation of the given joke.\n{joke}",
    input_variables=["joke"]
)

# Create parser
parser = StrOutputParser()

# First chain
chain1 = RunnableSequence( template1, model, parser)

# Parallel chain
parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": ( RunnableLambda(lambda x: {"joke": x}) | template2 | model | parser ),
    "word_count": RunnableLambda(lambda x: len(x.split()))
})

# Final chain
final_chain = chain1 | parallel_chain

# Execute chain
result = final_chain.invoke({"topic": "Artificial Intelligence"})

print(result)
