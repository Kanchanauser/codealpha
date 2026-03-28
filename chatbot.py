from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

questions = ["hi", "what is ai", "bye"]
answers = ["hello!", "AI means artificial intelligence", "goodbye!"]

def chatbot(user_input):
    all_text = questions + [user_input]
    
    vectorizer = CountVectorizer().fit_transform(all_text)
    similarity = cosine_similarity(vectorizer[-1], vectorizer[:-1])
    
    index = similarity.argmax()
    return answers[index]

while True:
    user = input("You: ")
    print("Bot:", chatbot(user))