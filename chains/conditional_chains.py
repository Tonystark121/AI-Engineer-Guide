
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import (
    StrOutputParser,
    PydanticOutputParser
)

from langchain_core.runnables import (
    RunnableParallel,
    RunnableBranch,
    RunnableLambda
)

from pydantic import BaseModel, Field
from typing import Literal

import os


try:
    # 1. Load environment variables
    load_dotenv()

    if not os.getenv("ANTHROPIC_API_KEY"):
        raise ValueError("ANTHROPIC_API_KEY is missing in .env file")

    # 2. Initialize model
    model = ChatAnthropic(
        model="claude-sonnet-4-5",
        temperature=0.7,
        max_tokens=2000
    )

    # 3. Define Pydantic schema
    class Sentiment(BaseModel):
        sentiment: Literal["Positive", "Negative"] = Field(
            description="Classify feedback as Positive or Negative"
        )

    # 4. Initialize output parsers
    parser = PydanticOutputParser(
        pydantic_object=Sentiment
    )

    parser1 = StrOutputParser()

    # 5. Sentiment analysis prompt
    template1 = PromptTemplate(
        template="""
        Analyze the sentiment of the following feedback.

        Feedback:
        {feedback}

        Classify it as either Positive or Negative.

        {format_instruction}
        """,
        input_variables=["feedback"],
        partial_variables={
            "format_instruction": parser.get_format_instructions()
        }
    )

    # 6. Negative sentiment prompt
    template2 = PromptTemplate(
        template="""
        The user has provided negative feedback.

        Feedback:
        {feedback}

        Generate a polite, empathetic response.
        Acknowledge the user's concerns and suggest improvement.
        """,
        input_variables=["feedback"]
    )

    # 7. Positive sentiment prompt
    template3 = PromptTemplate(
        template="""
        The user has provided positive feedback.

        Feedback:
        {feedback}

        Generate a friendly response.
        Appreciate the user's feedback and acknowledge
        the positive experience.
        """,
        input_variables=["feedback"]
    )

    # 8. Create sentiment chain
    sentiment_chain = template1 | model | parser

    # 9. Execute sentiment analysis and preserve feedback
    parallel_chain = RunnableParallel(
        feedback=RunnableLambda(lambda x: x["feedback"]),
        sentiment=sentiment_chain
    )

    # 10. Create conditional branches
    conditional_chain = RunnableBranch(
        (
            lambda x: x["sentiment"].sentiment == "Positive",
            template3 | model | parser1
        ),
        (
            lambda x: x["sentiment"].sentiment == "Negative",
            template2 | model | parser1
        ),
        RunnableLambda(
            lambda x: "No valid sentiment found."
        )
    )

    # 11. Complete sequential chain
    chain = parallel_chain | conditional_chain

    # 12. User feedback
    feedback = """
    The overall experience was good.
    The explanation was clear, informative, and easy to understand.
    I particularly liked the step-by-step guidance and practical examples.
    However, there is still some room for improvement in terms of
    clarity and detailed explanations.
    Overall, it was a helpful and productive experience.
    """

    # 13. Execute chain
    result = chain.invoke({
        "feedback": feedback
    })

    # 14. Display result
    print("\n========== FINAL RESPONSE ==========\n")
    print(result)

    # 15. Display execution graph
    chain.get_graph().print_ascii()


except ValueError as e:
    print(f"Configuration Error: {e}")

except Exception as e:
    print(f"\nError Type: {type(e).__name__}")
    print(f"Error Details: {e}")
