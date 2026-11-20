
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, Literal

load_dotenv()

model = ChatAnthropic(model="claude-opus-5-5")

# Define Schema
class Review(BaseModel):

    summarize: str = Field(
        description="Describe the whole scenario in brief"
    )

    sentiments: Literal["positive", "negative", "neutral"] = Field(
        description="Categorize the review sentiment"
    )

    pros: Optional[list[str]] = Field(
        default=None,
        description="List all the positive qualities mentioned in the review"
    )

    cons: Optional[list[str]] = Field(
        default=None,
        description="List all the negative qualities mentioned in the review"
    )

    key_themes: list[str] = Field(
        description="Write down all the key points discussed in the review"
    )

    reviewer_name: str = Field(
        description="Write down the name of reviewer"
    )

    reviewer_email: EmailStr = Field(default=None,
        description="Write down the email of reviewer"
    )


structured_output = model.with_structured_output(Review)

result = structured_output.invoke("""
The Samsung Galaxy A55 5G is an impressive smartphone with a stylish
design, excellent display, and reliable performance.

The camera takes beautiful pictures in daylight, and the battery
easily lasts a full day.

However, the charging speed could be faster, and the phone is
slightly heavy.

Pros:
- Excellent display quality.
- Good camera performance.
- Long-lasting battery.
- Premium design and build quality.
- Smooth everyday performance.

Cons:
- Charging could be faster.
- Slightly heavy.
- No charger included in the box in many markets.

Final Verdict:
Overall, the Samsung Galaxy A55 5G is a great smartphone.

Reviewed by:
rajeev
rajeev123
""")

print(result)
print(result.model_dump())
