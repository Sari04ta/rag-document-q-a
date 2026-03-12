import cohere
import uuid

class Chatbot:
    def __init__(self, vectorstore, cohere_api_key):
        self.vectorstore = vectorstore
        self.cohere_client = cohere.Client(cohere_api_key)
        
    def respond(self, user_query):
        #retrieve relevant info from vectorstore
        retrieved_info = self.vectorstore.retrieve(user_query)
        
        #generate response using cohere
        prompt = f"Question: {user_query}\n\nRelevant Information: {retrieved_info}\n\nAnswer:"
        response = self.cohere_client.generate(
            model="command-xlarge-20240108",
            prompt=prompt,
            max_tokens=200,
            temperature=0.7,
            stop_sequences=["\n"]
        )
        
        return response.generations, retrieved_info