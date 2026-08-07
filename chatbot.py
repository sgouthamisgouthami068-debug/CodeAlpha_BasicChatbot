def chatbot():
    print("=" * 45)
    print("🤖 Welcome to CodeAlpha Basic Chatbot")
    print("Type 'bye' to exit the chatbot.")
    print("=" * 45)

    while True:
        user = input("\nYou: ").lower()

        if user == "hello":
            print("Bot: Hi! Welcome.")
        elif user == "how are you":
            print("Bot: I'm fine, thanks! How about you?")
        elif user == "what is your name":
            print("Bot: I am CodeAlpha Chatbot.")
        elif user == "who created you":
            print("Bot: I was created using Python.")
        elif user == "thank you":
            print("Bot: You're welcome!")
        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()