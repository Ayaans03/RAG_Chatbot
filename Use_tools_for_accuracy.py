from google import genai
from google.genai import errors
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

try:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    config = types.GenerateContentConfig(
        tools=[types.Tool(google_search=types.GoogleSearch())]
    )

    response = client.models.generate_content_stream(
        model='gemini-2.5-flash',
        contents='What is NVIDIA RTX Spark in one line',
        config=config
    )

    for chunk in response:
        print(chunk.text, end="", flush=True)

except errors.ClientError as e:
    print(f"{e.code}, {e.message}")