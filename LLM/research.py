import streamlit as st
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()

model = ChatAnthropic(model="claude-sonnet-5-5")

st.header("Research Tool")

# The issue wth this is user can input anything basically this is static
# So we need to make it dynamic.
paper_input = st.selectbox("Select Research Paper Name", ['Attention is all you need', "Deep Residual Learning for Image Recognition", "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding", "Generative Adversarial Nets", "ImageNet Classification with Deep Convolutional Neural Networks"])
style_input = st.selectbox('Select Explanation style', ['Beginner', 'Code Oriented', 'Mathematical', 'Technical'])
length_input = st.selectbox('Select Explanation Length', ['Short 1-2 paragragh', 'Mediaum 3-5 paragragh', 'Long Detailed Explanation'])

#template
template = PromptTemplate(
    template ="""
        Please Summarize the research paper titled "{paper_input}" with the following specifications:
        Explanation Style: "{style_input}",
        Explanation length: "{length_input}"

    1. Mathematical details: include relevant mathematical equations if present in the paper. Explain the mathematical concepts using simple, intuitive code snippets, where applicable
    2. Analogies: Use simple analogies to simplify complex topics. If certain info is not present in the paper don't guess or hallucinate respond with insufficient knowledge available.

    Ensure the summary is clear, accurate, & aligned with the provided style in input length.
""",
input_variables=['paper_input', 'style_input', 'length_input'],
validate_template=True
)

template = load_prompt('template.json')
# user_input = st.text_input('Enter Your Prompts')

# prompt = template.invoke({
#     "paper_input": paper_input,
#     "style_input": style_input,
#     "length_input": length_input
# })
if st.button('Summarize'):
    # result = model.invoke(prompt)
    chain = template | model
    result = chain.invoke({
            "paper_input": paper_input,
            "style_input": style_input,
            "length_input": length_input
        })
    st.write(result.content[1])
