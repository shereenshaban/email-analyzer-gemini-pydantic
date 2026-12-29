import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

class EmailAnalysis(BaseModel):
    summary: str = Field(description="A concise one-line summary of the email")
    sentiment: str = Field(description="Sentiment: Positive, Negative, or Neutral")
    urgency: int = Field(description="Urgency score from 1 (low) to 5 (critical)")
    action_items: list[str] = Field(description="List of specific action items requested in the email")

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

email_text = """
Hi Team,
Unfortunately, the main database server went down 30 minutes ago and customers cannot log in.
Please investigate immediately and send me a root-cause report before 5:00 PM today.
Also, let's schedule a meeting tomorrow morning to review our backup plan.
Thanks,
Ahmed
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Analyze the following email and extract the required details:\n{email_text}",
    config=types.GenerateContentConfig(
        system_instruction="You are an expert assistant specialized in analyzing business emails accurately.",
        temperature=0.0,
        response_mime_type="application/json",
        response_schema=EmailAnalysis,
    ),
)

print(response.text)