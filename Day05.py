import random
"""
Goal: Make your chatbot more interactive and handle multiple inputs & responses.

Steps:

Enhance input handling

Allow multiple variations of the same intent.
Example: "hi", "hello", "hey" should all trigger the same response.

Add multiple responses

Randomize replies so the chatbot doesn’t sound repetitive.
Example: "Hi there!", "Hello!", "Hey! How are you?"

Expand conversation

Add at least 5 intents (greetings, weather, name, goodbye, fallback).

Use a dictionary or list of patterns & responses.
"""
responses = {
    "greeting": ["Hello!", "Hi there!", "Hey! How's it going?"],
    "goodbye": ["Goodbye!", "See you later!", "Bye! Take care!"],
    "name": ["I am PyBot 🤖", "You can call me ChatBuddy.", "I’m your friendly Python chatbot!"],
    "weather": ["It looks sunny ☀️", "Might rain today 🌧️", "I can't check weather yet, but I hope it's nice!"],
    "fallback": ["Sorry, I didn’t understand.", "Can you rephrase that?", "Hmm, not sure about that."]
}
# Patterns to classify input
patterns = {
    "greeting": ["hi", "hello", "hey"],
    "goodbye": ["bye", "goodbye", "see you"],
    "name": ["your name", "who are you"],
    "weather": ["weather", "temperature", "forecast"]
}
def classify(user_input):
    user_input = user_input.lower()
    for intent, keywords in patterns.items():
        if any(word in user_input for word in keywords):
            return intent
    return "fallback"

def chatbot():
    print("🤖 PyBot: Hello! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            print("🤖 PyBot:", random.choice(responses["goodbye"]))
            break
        intent = classify(user_input)
        print("🤖 PyBot:", random.choice(responses[intent]))
       
chatbot()
