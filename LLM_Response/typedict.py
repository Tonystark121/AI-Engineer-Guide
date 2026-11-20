from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from typing_extensions import TypedDict, Annotated, Optional, Literal

load_dotenv()

model = ChatAnthropic(model='claude-opus-5-5')

# Define Schema
class Review(TypedDict):
    summarize: Annotated[str, "Describe the whole scenario in brief"]
    sentiments: Annotated[Literal["pos", "neg", "nut"], "categorize the review in positive, negative, neutral"]
    key_themes: Annotated[list[str], "write down all the key points discussed in the review"]
    pros: Annotated[Optional[list[str]], "list me all the positive qualities mentioned in the review"]
    cons: Annotated[Optional[list[str]], "list me all the positive qualities mentioned in the review"]

structured_output = model.with_structured_output(Review)

result = structured_output.invoke("""
    The Samsung Galaxy A55 5G is an impressive smartphone with a stylish design, excellent display, and reliable performance. Its Super AMOLED display offers vibrant colours and sharp visuals, making it great for watching videos, gaming, and browsing.

    The camera takes beautiful pictures in daylight, and the battery easily lasts a full day with normal usage. The phone also offers smooth performance for everyday tasks and multitasking.

    However, the charging speed could be faster, and the phone is slightly heavy.

    Pros:

    Excellent display quality.

    Good camera performance.

    Long-lasting battery.

    Premium design and build quality.

    Smooth everyday performance.

    Cons:

    Charging could be faster.

    Slightly heavy.

    No charger included in the box in many markets.

    Final Verdict:

    Overall, the Samsung Galaxy A55 5G is a great smartphone for people looking for a good display, reliable camera, and solid battery life. It offers a good balance of features and performance.

    Recommended for everyday users!
""")

print(result)