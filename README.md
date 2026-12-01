# Week 01 Task – Weather Information App

## Description
A Python application that retrieves current weather
information for a given city using WeatherAPI.com.

## Features
- Connects to a public REST API using GET requests.
- Parses JSON responses.
- Uses a Weather class to store weather information.
- Displays a formatted weather summary.
- Loads API credentials from a .env file.
- Handles API and request errors.

## Technologies
- Python
- REST API
- Requests
- Python-dotenv

## Project Setup

1. Clone the repository.

2. Create a virtual environment:

   python -m venv .venv

3. Activate the environment:

   .venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a .env file and add your API key:

   WEATHER_API_KEY=your_api_key

## Run the Application

python main.py
