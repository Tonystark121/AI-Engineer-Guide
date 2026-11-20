
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

import os

try:
    # Load environment variables
    load_dotenv()

    if not os.getenv("ANTHROPIC_API_KEY"):
        raise ValueError("ANTHROPIC_API_KEY is missing in .env file")

    # Initialize models
    first_model = ChatAnthropic(
        model="claude-sonnet-4-5",
        temperature=0.7,
        max_tokens=2000
    )

    second_model = ChatAnthropic(
        model="claude-sonnet-4-5",
        temperature=0.7,
        max_tokens=2000
    )

    # Output parser
    parser = StrOutputParser()

    # First prompt: Generate notes
    template1 = PromptTemplate(
        template="""
        Generate detailed and well-structured notes
        on the following topic:

        {topic}
        """,
        input_variables=["topic"]
    )

    # Second prompt: Generate MCQs
    template2 = PromptTemplate(
        template="""
        Generate 10 multiple-choice questions (MCQs)
        on the following topic.

        Provide four options and the correct answer
        for each question.

        Topic:
        {topic}
        """,
        input_variables=["topic"]
    )

    # Run both chains in parallel
    parallel_chain = RunnableParallel({
        "notes": template1 | first_model | parser,
        "quizzes": template2 | second_model | parser
    })

    # Third prompt: Merge notes and quizzes
    template3 = PromptTemplate(
        template="""
        Combine the following notes and quizzes
        into one well-structured document.

        NOTES:
        {notes}

        QUIZZES:
        {quizzes}

        Format the final document properly.
        """,
        input_variables=["notes", "quizzes"]
    )

    # Merge chain
    merge_chain = template3 | first_model | parser

    # Complete sequential chain
    chain = parallel_chain | merge_chain

    # Input text
    text = """
    LangChain is a framework for building applications
    powered by large language models.

    It provides standard model interfaces, configurable
    agent harnesses, tools, middleware and integrations.

    LangGraph is a low-level orchestration framework
    for building advanced agentic workflows.

    LangSmith helps developers trace, debug and evaluate
    their LLM applications.
    """

    # Execute chain
    result = chain.invoke({
        "topic": text
    })

    print("\n========== FINAL DOCUMENT ==========\n")
    print(result)

    chain.get_graph().print_ascii()

except ValueError as e:
    print(f"Configuration Error: {e}")

except Exception as e:
    print(f"\nError Type: {type(e).__name__}")
    print(f"Error Details: {e}")
