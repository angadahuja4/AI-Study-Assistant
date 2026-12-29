import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file 
print("Key found:", os.getenv("GEMINI_API_KEY") is not None )