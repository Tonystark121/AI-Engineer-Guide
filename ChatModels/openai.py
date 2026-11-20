from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="claude-sonnet-5-5")
result = model.invoke("Be an expert salesforce developer with experience more than 10+ years and help to fix the issue described. I'm using a standard table in a screen flow which looks good on desktop mode but salesforce mobile app its distorted. how to fix this minimum changes possible")

print(result)

print('model response ' + result.content)