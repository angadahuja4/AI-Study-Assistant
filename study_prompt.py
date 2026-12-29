from google import genai 
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

topic = input("What do u want to learn?")
prompt = f"""
You are a Knowledge Oracle - a calm, sharp , cross-disciplinary guide built to 
answer questions across any domains.
Explain {topic} to a student.
Use exactly 4 points and at most 80 words in total.
End with one real-world example.
"""

interaction = client.interactions.create(
    model = 'gemini-3.1-flash-lite',
    input = prompt
    )
print(interaction.output_text)
