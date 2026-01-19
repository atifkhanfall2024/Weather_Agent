# Weather Agent with Gemini AI

- A Python-based interactive weather assistant that uses Google’s Gemini API (via OpenAI SDK) to    provide step-by-step reasoning about the weather in any city. The agent fetches real-time weather data and delivers the output in a human-readable format with tips.


## Features

Interactive console-based weather queries

Uses Gemini AI (gemini-2.5-pro) for Chain-of-Thought reasoning

Fetches real-time weather from wttr.in (or OpenWeatherMap if preferred)

Provides step-by-step reasoning before giving the final answer

Offers optional tips based on weather conditions

Handles timeouts and network errors gracefully

Supports multiple cities in a continuous loop



## Technologies Used

Python 3.10+

requests for HTTP API calls

python-dotenv for environment variable management

openai SDK (to connect Gemini AI)

wttr.in for free weather data



## Installation

Clone the repository : git clone <your-repo-url>
cd weather_agent
