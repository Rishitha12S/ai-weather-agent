from mcp_tool import get_weather

def run_agent(city):
    data = get_weather(city)

    temp = data['temp']
    condition = data['condition']

    # Add simple intelligence
    if temp == "N/A":
        suggestion = "⚠️ Unable to fetch weather."
    elif temp > 33:
        suggestion = "🔥 It's very hot, stay hydrated!"
    elif temp < 25:
        suggestion = "🧥 It's cool, you might need a jacket."
    else:
        suggestion = "😊 Weather looks pleasant!"

    response = f"""
Weather Report 🌤️
City: {data['city']}
Temperature: {temp}°C
Condition: {condition}

Suggestion: {suggestion}
"""
    return response