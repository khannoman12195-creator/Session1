
from dotenv import load_dotenv
from groq import Groq
import os

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API KEY NOT FOUND")
else:
    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": "Say Hello World"}
            ]
        )

        print("API KEY WORKING")
        print("AI Response:", response.choices[0].message.content)

    except Exception as e:
        print("API TEST FAILED:", e)
