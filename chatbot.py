def chatbot(user_input):
    if "hello" in user_input.lower():
        return "Hi"
    elif "how are you" in user_input.lower():
        return "I'm fine"
    elif "bye" in user_input.lower():
        return "Goodbye"
    else:
        return "I'm not sure how to respond to that. Can you please rephrase?"
while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Chatbot:", response)
    if user_input.lower() == "bye":
        break   
