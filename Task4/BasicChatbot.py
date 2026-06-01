import random
from datetime import datetime
def start_advanced_chat():
    print("Welcome to the Basic Chatbot!")
    print("Type 'bye', 'quit', or 'exit' to end the conversation.")
    print("-" * 50)

    user_name = None

    greetings = [
        "Hi there!",
        "Hello!",
        "Hey! How can I help you today?",
        "Greetings!"
    ]

    how_are_you = [
        "I'm doing fantastic, thanks for asking!",
        "I'm just a bunch of code, but I feel great!",
        "All systems are running smoothly."
    ]

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why do cricket analysts make great programmers? They really know how to handle boundaries!",
        "There are 10 types of people in the world: those who understand binary, and those who don't."
    ]

    while True:
        prompt_name = user_name if user_name else "You"
        user_input = input(f"{prompt_name}: ").strip().lower()

        if not user_input:
            print("Chatbot: You didn't say anything! I'm still here.")
            continue

        if user_input in ['bye', 'quit', 'exit']:
            print(f"Chatbot: Bye{' ' + user_name if user_name else ''}! Have a great day.")
            break

        elif "my name is" in user_input:
            words = user_input.split("my name is ")
            if len(words) > 1 and words[1].strip():
                user_name = words[1].strip().title()
                print(f"Chatbot: Nice to meet you, {user_name}!")
            else:
                print("Chatbot: I didn't quite catch your name.")

        elif any(word in user_input for word in ['hello', 'hi', 'hey', 'greetings']):
            print(f"Chatbot: {random.choice(greetings)}")

        elif 'how are you' in user_input:
            print(f"Chatbot: {random.choice(how_are_you)}")

        elif 'time' in user_input:
            current_time = datetime.now().strftime("%I:%M %p")
            print(f"Chatbot: The current time is {current_time}.")

        elif 'joke' in user_input:
            print(f"Chatbot: {random.choice(jokes)}")

        elif 'name' in user_input:
            print("Chatbot: I am the Basic Chatbot.")

        else:
            print("Chatbot: I'm still learning! Try telling me your name, asking for a joke, or checking the time.")


if __name__ == "__main__":
    start_advanced_chat()