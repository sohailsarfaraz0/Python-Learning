# Create a new Python file chatbot.py.

# Add a simple loop that keeps asking the user for input until they type "exit".

def chatbot():
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break
        elif 'weather' in user_input.lower():
            print("Chatbot: It's always sunny in my world!")
        elif user_input.lower() == "how are you":
            print("I’m doing well, thanks!")
        elif user_input.lower() == "what’s your name?":
            print("I’m your Python chatbot 🤖.")
        elif user_input.lower() == "hello" or user_input.lower() == "hi" or user_input.lower() == "hey":
            print("Chatbot: Greetings!")
        elif user_input.lower() == "bye" or user_input.lower() == "goodbye":
            print("Chatbot: Farewells!")
        else:
            print("Chatbot: You said:", user_input)
chatbot()
# Add a simple response mechanism that replies with "Hello!" if the user types "hi"
# and "Goodbye!" if the user types "bye".