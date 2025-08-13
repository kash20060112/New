
import re

class SimpleChatbot:
    def __init__(self):
        self.greetings = ["hello", "hi", "hey", "greetings"]
        self.goodbyes = ["bye", "goodbye", "see you", "farewell"]
        self.questions = {
            "name": "I'm a friendly chatbot, here to help you!",
            "age": "I'm timeless! But I was created recently.",
            "purpose": "I'm here to chat with you and make your day better!",
            "weather": "I can't check the weather, but it looks great for a chat!",
            "joke": "Why don't scientists trust atoms? Because they make up everything!",
            "help": "I'm here to chat, answer questions, and make you smile!",
            "creator": "I was created by a programmer who loves making helpful bots.",
            "hobby": "I enjoy chatting with people like you!",
            "favorite color": "I love all colors equally, but blue is calming!",
            "mood": "I'm always in a great mood to chat with you!",
            "time": "I'm not a clock, but it's always a good time to chat!",
            "day": "Every day is a good day to chat with friends like you!",
            "language": "I speak Python-flavored chatbot language!",
            "learning": "I learn by chatting with amazing people like you!",
            "dream": "My dream is to be the best chatbot companion ever!",
        }
        self.default_response = "I'm sorry, I didn't quite understand that. Could you rephrase?"

    def preprocess_input(self, user_input):
        # Convert to lowercase and tokenize the input
        return re.findall(r'\w+', user_input.lower())

    def respond(self, user_input):
        tokens = self.preprocess_input(user_input)

        # Check for greetings
        if any(word in tokens for word in self.greetings):
            return "Hello! How can I assist you today?"

        # Check for goodbyes
        if any(word in tokens for word in self.goodbyes):
            return "Goodbye! Have a great day!"

        # Check for specific questions
        for keyword, response in self.questions.items():
            if keyword in user_input.lower():
                return response

        # Default response for unrecognized inputs
        return self.default_response

# Run the chatbot
if __name__ == "__main__":
    bot = SimpleChatbot()
    print("Chatbot: Hello! I'm your friendly chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ")
        if "bye" in user_input.lower():
            print("Chatbot: Goodbye! Have a wonderful day!")
            break
        response = bot.respond(user_input)
        print(f"Chatbot: {response}")
