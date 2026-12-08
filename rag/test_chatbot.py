from chatbot import ask_chatbot

question = "How can we retain customers who have not logged in for 30 days?"

answer = ask_chatbot(question)

print("\nUser Question:")
print(question)

print("\nRAG Chatbot Answer:")
print(answer)