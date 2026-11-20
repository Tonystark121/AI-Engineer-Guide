from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()
model = ChatAnthropic(model = "claude-sonnet-5-5")
chat_history = []

# The major problem here ai is unaware of context and previous conversation, stateless request.
# how to

while True:
    user_input = input('YOU: ')
    if user_input == 'exit':
        break
    chat_history.append(user_input)
    result = model.invoke(chat_history)
    print(result.content)
    chat_history.append(result.content)

print(chat_history)
