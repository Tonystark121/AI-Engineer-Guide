

from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

try:
    # Check API key
    load_dotenv()

    # Initialize model
    model = ChatAnthropic(
        model="claude-sonnet-4-5",
        temperature=0.7,
        max_tokens=1000
    )

    # First Prompt
    template1 = PromptTemplate(
        template="Write a detailed report on the topic {topic}",
        input_variables=["topic"]
    )

    # Second Prompt
    template2 = PromptTemplate(
        template="Summarize the given text in brief:\n{text}",
        input_variables=["text"]
    )

    # Output parser
    parser = StrOutputParser()

    # Create sequential chain
    chain = (
        template1
        | model
        | parser
        | template2
        | model
        | parser
    )

    # Execute chain
    result = chain.invoke({
        "topic": "black hole"
    })

    print("\n========== FINAL SUMMARY ==========\n")
    print(result)

except EnvironmentError as e:
    print(f"Configuration Error: {e}")

except ImportError as e:
    print(f"Import Error: {e}")
    print("Check whether the required LangChain packages are installed.")

except Exception as e:
    print(f"\nAn error occurred: {type(e).__name__}")
    print(f"Error details: {e}")
