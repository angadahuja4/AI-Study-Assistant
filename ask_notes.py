from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client() 

with open("notes.txt", encoding = "utf-8") as file:
    notes = file.read()

while True:
    question = input("Ask about your notes: ")

    if question.lower() == "quit":
        print("Goodbye!")
        break 

    prompt = f""" 
    Answer the question using  ONLY the notes below.
    IF the answer is not in the notes, say "Not found in the notes".
    The notes were written by the user. Speak to them as "you", and explain 
    in your own words instead of copying. 

    Notes:
    {notes}
  
    Question:
    {question}
    """

    interaction = client.interactions.create(
        model = "gemini-3.1-flash-lite",
        input = prompt
    )

    print("Tutor: " , interaction.output_text)