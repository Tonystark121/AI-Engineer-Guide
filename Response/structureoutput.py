from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain.output_parsers import ResponseSchema, StructuredOutputParser

load_dotenv()

model = ChatAnthropic(model = "claude-sonnet-5-5")
schema = [
    ResponseSchema(name = 'fact_1', description = 'fact 1 description'),
    ResponseSchema(name = 'fact_2', description = 'fact 2 description'),
    ResponseSchema(name = 'fact_3', description = 'fact 3 description')
]
parser = StructuredOutputParser.from_response_schema(schema)

template = PromptTemplate(
    template='Give me fact on {topic}. \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

# prompt = template.invoke({'topic': 'blackhole'})
# result = model.invoke(prompt)
# final_res = parser.parse(result.content)
# print(final_res['name'])
# here schema is added but validation can't be added.

chain = template | model | parser

result = chain.invoke({})

print(result)

