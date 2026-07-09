import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def get_recommendation(object_name):

    prompt = f"""
You are an AI waste management expert.

The detected waste object is: {object_name}

Return ONLY valid JSON in this format:

{{
"category":"",
"disposal":"",
"impact":"",
"tip":""
}}

Example:

{{
"category":"Recyclable Plastic",
"disposal":"Blue Recycling Bin",
"impact":"Plastic waste pollutes the environment if not recycled.",
"tip":"Reuse the bottle whenever possible."
}}

Do not return markdown.
Do not return explanations.
Only return JSON.
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    # Remove markdown if Gemini returns it
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)