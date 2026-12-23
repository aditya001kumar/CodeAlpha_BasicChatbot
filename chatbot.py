print("Welcome to CodeAlpha Chatbot!")
print("Type 'bye' to exit the chatbot.")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hello! How can I help you?")
    elif user_input == "how are you":
        print("Bot: I'm doing great! How about you?")

    elif user_input == "what is your name":
        print("Bot: I'm CodeAlpha Bot!")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        