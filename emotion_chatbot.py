import spacy
from transformers import pipeline
from flask import Flask, request, jsonify
import requests

# Load spaCy NLP model
nlp = spacy.load("en_core_web_sm")

# Load Hugging Face Transformers model
qa_pipeline = pipeline("question-answering")

# Flask setup for chatbot interface
app = Flask(__name__)

# Example services: Weather and FAQ
def get_weather(city):
    api_key = "ChatbotWeatherKey"  # Replace with your API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"] - 273.15
        return f"The weather in {city} is {temp:.2f}°C."
    return "I couldn't fetch the weather. Please try again."

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    doc = nlp(user_input)
    
    if "weather" in user_input:
        city = [ent.text for ent in doc.ents if ent.label_ == "GPE"]
        if city:
            return jsonify({"response": get_weather(city[0])})
        else:
            return jsonify({"response": "Please specify a city for the weather."})
    
    # Default to FAQ with Hugging Face pipeline
    context = "You can ask me about services, the weather, or general knowledge!"
    response = qa_pipeline({"question": user_input, "context": context})
    return jsonify({"response": response["answer"]})

if __name__ == "__main__":
    app.run(debug=True)
