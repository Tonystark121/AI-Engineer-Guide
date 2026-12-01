import random
# PromptTemplate
class TestTemplate:
    def __init__(self, template, input_variable):
        self.template = template
        self.input_variable = input_variable

    def format(self, input_dict):
        return self.template.format(**input_dict)

# My LLM
class LLM:
    def __init__(self):
        print('LLM created successfully')

    def predict(self, prompt):
        self.prompt = prompt
        response_list = [
            'Capital of India is Delhi',
            'Virat Kolhi is an Indian Cricketer',
            'AI is not good for Engineers',
            'India has a great civilization'
        ]

        return random.choice(response_list)



# cMy chain

class TestChain:
    def __init__(self, llm, template):
        self.llm = llm
        self.template = template

    def run(self, input_dict):
        prompt = self.template.format(input_dict)
        result = self.llm.predict(prompt)
        print(prompt)
        return result

        

# How we generally work in Langchain

# create a model
model = LLM()

# create a prompt template
template = TestTemplate(
    template='write a {length} poem on {topic}',
    input_variable=['length', 'topic']
)

# prompt = template.format({'length':'short', 'topic': 'Mother' })

# print(prompt)

# print(model.predict(prompt=prompt))

chain = TestChain(model, template)

res = chain.run({'length': 'short', 'topic':'Mother'})

print(res)