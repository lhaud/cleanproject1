from dotenv import load_dotenv
import os
from openai import OpenAI

# Load the environment variables from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Initialize the OpenAI client
client = OpenAI(api_key=api_key)

# Send a test message to ChatGPT
response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": "Hello ChatGPT from macOS!"}]
    messages=[{"role": "user", "content": "Hello ChatGPT from Docker!"}]
)

# Print the reply
print(response.choices[0].message.content)
