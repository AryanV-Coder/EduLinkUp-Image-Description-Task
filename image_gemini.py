# Using Gemini API key for this task because OpenAI API key is paid

from google import genai  # Import Gemini AI SDK
from dotenv import load_dotenv  # For loading environment variables
from PIL import Image

# Load .env file
load_dotenv() 

client = genai.Client()

# Generate AI Response
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=[
        "Comment on this image in only 4 lines : ",
        Image.open("image.png")
    ]
)

print(response.text)
