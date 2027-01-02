with open("notes.txt", encoding = "utf-8") as file:
    notes = file.read() 

chunks =[]

for piece in notes.split("\n\n"):
    piece = piece.strip()
    if piece !="":
        chunks.append(piece)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity 

vectorizer = TfidfVectorizer(stop_words = "english") # remove common words like a , the , is etc.
chunk_vectors = vectorizer.fit_transform(chunks)

question = input("Ask about ur notes:") 
question_vector = vectorizer.transform([question])

scores = cosine_similarity(question_vector , chunk_vectors)[0] # [0] because we only have 1 question vector and we want the first row of the result
print(scores.round(2)) # round to 2 decimal places

best = scores.argmax() 
if scores[best] == 0:
    print("Not found in the notes") 
else:
    print(chunks[best])


