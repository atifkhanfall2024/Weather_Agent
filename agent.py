from openai import OpenAI
from dotenv import load_dotenv
import os
import requests

# Load environment variables
load_dotenv()
key = os.getenv("GEMINI")
if not key:
    raise ValueError("GEMINI API key not found in .env")

# Initialize OpenAI / Gemini client
client = OpenAI(
    api_key=key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Function to fetch real weather safely
def weather(city: str) -> str:
    city_clean = city.strip().replace(" ", "+")  # Clean city name for URL
    url = f"https://wttr.in/{city_clean}?format=%C+%t"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return f"The weather in {city} is {response.text}"
    except requests.exceptions.Timeout:
        return f"Request timed out for {city}."
    except requests.exceptions.RequestException as e:
        return f"Unable to fetch weather for {city}. Error: {str(e)}"

# System prompt template with placeholder for real weather
System_Prompt_Template = """
You are a helpful weather assistant. 
Whenever I ask about the weather in a city, follow these steps carefully:

Step 1: Identify the city and country from the user input.  
Step 2: Decide the current date and time in that city.  
Step 3: Determine what weather information to provide (temperature, condition, humidity, wind speed).  
Step 4: Use the following weather data to reason:
{real_weather_data}
Step 5: Present the result clearly in a human-readable format.  
Step 6: Optionally, provide a short tip based on the weather (like "carry an umbrella" if rainy).  

Do not skip any step. Show your reasoning in each step, then give the final result.
"""

# Main interactive loop
def main():
    while True:
        prompt = input("> ").strip()
        if prompt.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Get real weather
        real_weather_data = weather(prompt)

        # Insert real weather into system prompt
        system_prompt = System_Prompt_Template.format(real_weather_data=real_weather_data)

        # Call Gemini API
        response = client.chat.completions.create(
            model="gemini-2.5-flash",  # better for reasoning
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Please tell me the weather in {prompt}."}
            ]
        )

        # Print AI's response
        print("\n" + response.choices[0].message.content + "\n")

if __name__ == "__main__":
    main()
