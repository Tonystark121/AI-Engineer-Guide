
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate

# Load model locally
llm = HuggingFaceEndpoint(
    model_id="google/gemma-4-E2B-it",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 300,
        "temperature": 0.7,
        "do_sample": True
    },
    model_kwargs={
        "device_map": "auto",
        "torch_dtype": "auto"
    }
)

model = ChatHuggingFace(llm=llm)

# First Prompt
template1 = PromptTemplate(
    template="Write a detailed report on the topic {topic}",
    input_variables=["topic"]
)

prompt1 = template1.invoke({"topic": "black hole"})

result1 = model.invoke(prompt1)

# Second Prompt
template2 = PromptTemplate(
    template="Summarize the given text in brief:\n{text}",
    input_variables=["text"]
)

prompt2 = template2.invoke({"text": result1.content})

result2 = model.invoke(prompt2)

print("DETAILED REPORT:")
print(result1.content)

print("\nSUMMARY:")
print(result2.content)
