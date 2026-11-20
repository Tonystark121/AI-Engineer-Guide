from langchain_core.prompts import PromptTemplate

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

template.save('template.json')