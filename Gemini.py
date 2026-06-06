from google import genai
from dotenv import load_dotenv
load_dotenv()
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# response = client.models.generate_content_stream(
#     model="gemini-3.5-flash",
#     contents="Explain how AI works in detail"
# )

# for chunk in response:
#     print(chunk.text, end="", flush=True)

chat = client.chats.create(model="gemini-3.5-flash")
response1 = chat.send_message("I have 2 dogs in my house")
print("Response 1:", response1.text)

response2 = chat.send_message("How many paws are in my house")
print("Response 2:", response2.text)