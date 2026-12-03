import os
import sys
from dotenv import load_dotenv
from groq import Groq

# Ensure UTF-8 output encoding on Windows terminal
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Load environment variables from .env
load_dotenv()

# Read Groq API key and model
api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

# Validate configuration
if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env")

if not model:
    raise ValueError("GROQ_MODEL is missing in .env")

# Initialize Groq client
client = Groq(api_key=api_key)

# Send our first request
response = client.chat.completions.create(
    model=model,
    messages=[
        {
            "role": "system",
            "content": "You are PathPilot AI, a helpful personalized career coach."
        },
        {
            "role": "user",
            "content": "Introduce yourself and explain how you can help someone achieve their career goals."
        }
    ]
)

# Display the response
print("PathPilot AI connection successful!")
print(response.choices[0].message.content)
