
import nltk
from nltk.chat.util import Chat, reflections

# Download NLTK data if not already done (uncomment if needed)
# nltk.download('punkt')

# Define pairs of patterns and responses for the chatbot
pairs = [
    (r'what is the capital of france\?', ["The capital of France is Paris."]),
    (r'who discovered gravity\?', ["Gravity was discovered by Sir Isaac Newton."]),
    (r'what is the formula for water\?', ["The chemical formula for water is H2O."]),
    (r'who wrote romeo and juliet\?', ["Romeo and Juliet was written by William Shakespeare."]),
    (r'what is the speed of light\?', ["The speed of light is approximately 299,792 kilometers per second (in vacuum)."]),
    (r'how many continents are there\?', ["There are seven continents: Africa, Antarctica, Asia, Australia, Europe, North America, and South America."]),
    (r'bye|exit|quit', ["Goodbye! Keep learning and have a great day!"])
]

# Default response for unknown questions
default_response = "I'm sorry, I don't have an answer for that. Could you ask something else?"

# NLP-based Chatbot implementation
class EducationChatbot(Chat):
    def respond(self, input_string):
        response = super().respond(input_string)
        return response if response else default_response

if __name__ == "__main__":
    print("Welcome to the Education Chatbot! Ask me anything or type 'exit' to end.")

    # Initialize the chatbot
    chatbot = EducationChatbot(pairs, reflections)

    while True:
        user_input = input("You: ").strip().lower()

        if user_input in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye! Keep learning and have a great day!")
            break

        response = chatbot.respond(user_input)
        print(f"Chatbot: {response}")
