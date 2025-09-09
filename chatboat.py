def chatbot():
    print(" Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        # Take user input
        user_input = input("You: ").lower().strip()
        
        # Rule-based responses
        if user_input == "hello":
            print(" Chatbot: Hi!")
        elif user_input == "how are you":
            print(" Chatbot: I'm fine, thanks! How about you?")
        elif user_input in ["bye", "goodbye", "exit"]:
            print("Chatbot: Goodbye! Have a nice day. 👋")
            break
        else:
            print("Chatbot: Sorry, I don’t understand that.")

# Run the chatbot
chatbot()
