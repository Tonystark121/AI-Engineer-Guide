
import random
from abc import ABC, abstractmethod


class Runnables(ABC):
    @abstractmethod
    def invoke(self, input_data):
        pass


# Prompt Template
class TestTemplate(Runnables):
    def __init__(self, template, input_variable):
        self.template = template
        self.input_variable = input_variable

    def invoke(self, input_dict):
        return self.template.format(**input_dict)


# LLM
class LLM(Runnables):
    def __init__(self):
        print("LLM created successfully")

    def invoke(self, prompt):
        response_list = [
            "Capital of India is Delhi",
            "Virat Kohli is an Indian Cricketer",
            "AI is not good for Engineers",
            "India has a great civilization"
        ]

        return {"response": random.choice(response_list)}

# My test Chain creation
class TestChain:
    def __init__(self, llm, template):
        self.llm = llm
        self.template = template

    def run(self, input_dict):
        prompt = self.template.format(input_dict)
        result = self.llm.predict(prompt)
        print(prompt)
        return result


# Output Parser
class StrOutputParser(Runnables):
    def invoke(self, response_data):
        return response_data["response"]


# Runnable Chain
class RunnableChain(Runnables):
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data


# Sequential Chain
class SequentialChain(Runnables):
    def __init__(self, chain1, chain2):
        self.chain1 = chain1
        self.chain2 = chain2

    def invoke(self, input_data):
        # Execute first chain
        output1 = self.chain1.invoke(input_data)

        # Pass first chain output to second chain
        output2 = self.chain2.invoke({
            "poem": output1
        })

        return output2


# Create components
model = LLM()

template1 = TestTemplate(
    "Generate a {length} poem on {topic}.",
    ["length", "topic"]
)

template2 = TestTemplate(
    "Explain the given poem in Hindi:\n{poem}",
    ["poem"]
)

parser = StrOutputParser()


# Create individual chains
chain1 = RunnableChain([template1, model, parser])

chain2 = RunnableChain([template2, model, parser])


# Merge both chains
final_chain = SequentialChain(chain1, chain2)


# Execute both chains together
result = final_chain.invoke({
    "length": "Short",
    "topic": "Mother"
})

print("\nFinal Output:")
print(result)
