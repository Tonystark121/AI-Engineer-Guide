from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatAnthropic(model = "claude-sonnet-5-5")

parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me the name, age, city of a fictional character. \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

# prompt = template.format()
# result = model.invoke(prompt)
# final_res = parser.parse(result.content)
# print(final_res['name'])
# schema can't be enforced -> this is the biggest flaw of jsonparser

chain = template | model | parser

result = chain.invoke({})

print(result)

