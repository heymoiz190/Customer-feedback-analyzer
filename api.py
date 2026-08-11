import os
import json
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = FastAPI()


class Review(BaseModel):
    text: str


class Analysis(BaseModel):
    label: str
    score: int
    theme: str


@app.post("/analyze", response_model=Analysis)
def analyze(review: Review):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": (
                    "Analyze this customer review.\n"
                    "Return ONLY valid JSON in this format:\n"
                    '{"label":"positive","score":5,"theme":"service"}\n\n'
                    f"Review: {review.text}"
                ),
            }
        ],
        temperature=0,
    )

    result = json.loads(response.choices[0].message.content)
    return result