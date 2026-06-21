import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

_client = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found. Please check your .env file.")
        _client = OpenAI(api_key=api_key)
    return _client


def generate_analysis(prompt: str) -> dict:
    client = _get_client()

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert product research analyst. "
                        "Always respond with valid JSON only. "
                        "Never use markdown formatting or code blocks. "
                        "Base all claims strictly on the provided search results."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
        )
    except Exception as e:
        raise RuntimeError(f"OpenAI API call failed: {e}")

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("OpenAI returned an empty response.")

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Failed to parse JSON from LLM response: {e}")
