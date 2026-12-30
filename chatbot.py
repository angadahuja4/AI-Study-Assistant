from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

previous_id = None 

while True:
    question = input("You:")

    if question.lower() == "quit":  # With the help of .lower(), it will accept "quit" also.
        print("Goodbye!") 
        break 

    prompt = f"""(You are a Knowledge Oracle - a calm, sharp , cross-disciplinary guide built to 
        answer questions across any domains.
        Answer this question for a student : {question}
        Use exactly 4 points and at most 80 words in total.
        End with one real-world example.)"""

    interaction = client.interactions.create(
        model = "gemini-3.1-flash-lite",
        input = prompt,
        previous_interaction_id=previous_id
    )

    print("Tutor:" , interaction.output_text )
    previous_id = interaction.id 



