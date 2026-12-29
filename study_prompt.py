from google import genai 
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

topic = input("What do u want to learn?")
prompt = f"Explain {topic} to a second-year student in short 3 points."

interaction = client.interactions.create(
    model = 'gemini-3.1-flash-lite',
    input = prompt
    )
print(interaction.output_text)
