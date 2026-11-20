from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatAnthropic(model = "claude-sonnet-5-5")

class Person:
    name = str = Field(description='Name of the person'),
    age = int = Field(gt=18, description='age should be greater than 18')
    city = str = Field(description='Name of the city')



parser = PydanticOutputParser(pydantic_object=Person)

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


###########

# StrOutputParser -> return string as output parser
# JsonOutputParser -> in json format again no schema & no validation
# StructuredOutputParser -> return schema format but no validation
# PydanticOutputParser -> return in both schema & validation format
