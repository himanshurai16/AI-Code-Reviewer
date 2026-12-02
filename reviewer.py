import os
from dotenv import load_dotenv
from google import genai

from prompt import get_review_prompt

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Check API key
if not API_KEY:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)


# Function to review code
def review_code(language, code):

    prompt = get_review_prompt(language, code)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text