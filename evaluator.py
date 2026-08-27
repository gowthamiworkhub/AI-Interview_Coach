import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is not set. Please add it to your .env file."
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)


def evaluate_answer(question, answer):

    prompt = f"""
You are an expert technical interview evaluator.

Evaluate the candidate's answer to the interview question.

Interview Question:
{question}

Candidate Answer:
{answer}

Give scores from 0 to 10 for:

- relevance
- completeness
- technical_quality
- clarity
- confidence

Also provide overall feedback.

Return ONLY valid JSON in exactly this format:

{{
    "relevance": 0,
    "completeness": 0,
    "technical_quality": 0,
    "clarity": 0,
    "confidence": 0,
    "overall_feedback": "..."
}}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are an expert interview evaluator. Return only valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    return json.loads(content)
