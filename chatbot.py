
# Basic Chatbot Project

# Create a chatbot function
def chatbot():

    print("==============================")
    print("       WELCOME TO CHATBOT")
    print("==============================")

    print("Hello! I am your Python chatbot.")
    print("Type 'bye' to end the conversation.")

    # Start conversation loop
    while True:

        # Get user input
        user_input = input("\nYou: ").strip().lower().rstrip("?.!")

        # Check user message
        if user_input == "hello":
            print("Bot: Hi! How are you?")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: I am a Python chatbot.")

        elif user_input == "help":
            print("Bot: You can say hello, ask how I am, or say bye.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break

        else:
            print("Bot: Sorry, I don't understand that message.")

# Call the chatbot function
chatbot()
