# Rule-based extraction logic
import os
import re

from openai import OpenAI
import google.generativeai as genai

USE_LLM=os.getenv("USE_LLM","false").lower() == "true"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

def extract_accident_info(description:str):
    """Simple rule-based parser to extract injured count and accident type."""
    injured_count = 0
    accident_type = "unknown"

    match=re.search(r"(\d+)\s*(injured|people|persons)?",description.lower())
    if match:
        injured_count = int(match.group(1))
    else:
        for word, num in NUMBER_WORDS.items():
            if f"{word} injured" in description.lower() or f"{word} people" in description.lower():
                injured_count = num
                break

    # Extract accident type (bike, car, bus, etc.)
    if "bike" in description.lower:
        accident_type = "bike accident"
    elif "car" in description.lower():
        accident_type = "car accident"
    elif "truck" in description.lower():
        accident_type = "truck accident"
    elif "motor" in description.lower():
        accident_type = "motor accident"
    elif "bicycle" in description.lower():
        accident_type = "bicycle accident"
    elif "bus" in description.lower():
        accident_type = "bus accident"
    return injured_count, accident_type

def extract_accident_info_using_llm(description:str):
    """LLM"""
    try:
        if OPENAI_API_KEY:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "Extract injured count and accident type from text."},
                    {"role": "user", "content": description},
                ],
            )
            text = response.choices[0].message.content

        elif GEMINI_API_KEY:
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content(
                f"Extract injured count and accident type from: {description}. "
                f"Return JSON with keys injured_count and accident_type."
            )
            text = response.text

        else:
            return extract_accident_info(description)

        match = re.search(r'(\d+).*?"?([a-zA-Z ]+accident)"?', text, re.IGNORECASE)
        if match:
            return int(match.group(1)), match.group(2).strip()

        return extract_accident_info(description)

    except Exception as e:
        print(f"LLM parsing failed: {e}")
        return extract_accident_info(description)
def parse_accident_details(description: str):
    if USE_LLM:
        return extract_accident_info_using_llm(description)
    return extract_accident_info(description)