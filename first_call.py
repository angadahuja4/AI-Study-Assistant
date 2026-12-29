from dotenv import load_dotenv 
from google import genai

load_dotenv() # load ur key from .env  
client = genai.Client()  # connects to gemini using that key 

interaction = client.interactions.create( 
    model = "gemini-3.1-flash-lite", 
    input = "What is Object-Oriented-Programming in java? Explain it in 3 short points for a beginner."\
        )
print(interaction.output_text)