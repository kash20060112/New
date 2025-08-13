import os

api_key = os.getenv("WEATHER_API_KEY")  # Ensure the environment variable is set
if api_key:
    print(f"Your Weather API Key is: {api_key}")
else:
    print("Weather API Key is not set in the environment variables.")
