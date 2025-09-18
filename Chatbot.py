import datetime
import random

API_KEY = "your_api_key_here"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    try:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            return f"🌡️ {city.title()}: {data['main']['temp']}°C, {data['weather'][0]['description']}"
        else:
            return "⚠️ Sorry, I couldn't find that city."
    except:
        return "⚠️ Weather service not available."

def chatbot():
    print("🤖 Chatbot: Hi! I'm PyBot. What's your name?")
    name = input("You: ")
    print(f"Bot: Nice to meet you, {name}! Type 'bye' to exit.")

    memory = {}

    responses = {
        "hi": ["Hello!", "Hi there!", "Hey! How's it going?"],
        "hello": ["Hello!", "Hi there!", "Hey!"],
        "how are you": [
            "I'm doing great, thanks for asking!",
            "Pretty good! What about you?",
            "Feeling awesome today 😃"
        ],
        "time": [f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"],
        "date": [f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}"],
        "joke": [
            "Why don’t skeletons fight each other? They don’t have the guts 😂",
            "Why did the computer go to the doctor? Because it caught a virus! 💻",
            "Why don’t programmers like nature? Too many bugs 🐛"
        ],
        "quote": [
            "🌟 Believe in yourself!",
            "💪 Every day is a new beginning.",
            "🚀 Keep pushing forward!"
        ],
        "fact": [
            "🐼 Did you know? Pandas spend around 14 hours a day eating bamboo!",
            "🌍 The Earth is about 4.5 billion years old.",
            "🦒 A giraffe's tongue can be up to 45 cm long!"
        ],
        "bye": ["Goodbye 👋", "See you later!", "Take care!"]
    }

    while True:
        user = input(f"{name}: ").lower()

        if user == "bye":
            print("Bot:", random.choice(responses["bye"]))
            break

        elif "weather" in user:
            city = input("Bot: Which city? ")
            print("Bot:", get_weather(city))

        elif "calc" in user or "calculate" in user:
            print("Bot: Enter math expression (e.g., 5+3*2):")
            expr = input(f"{name}: ")
            try:
                result = eval(expr)
                print(f"Bot: The result is {result}")
            except:
                print("Bot: Sorry, I couldn't calculate that.")

        elif "my favorite color is" in user:
            color = user.split("is")[-1].strip()
            memory["color"] = color
            print(f"Bot: Got it! I'll remember your favorite color is {color}.")
        elif "what is my favorite color" in user:
            if "color" in memory:
                print(f"Bot: Your favorite color is {memory['color']} 🎨")
            else:
                print("Bot: I don't know yet. Tell me!")

        else:
            found = False
            for key in responses:
                if key in user:
                    print("Bot:", random.choice(responses[key]))
                    found = True
                    break

            if not found:
                print("Bot: Hmm, I don’t understand that 🤔")

if __name__ == "__main__":
    chatbot()
