import random
from nlp import detect_intent
from tasks import add_task, list_tasks
from weather import get_weather
from calender import add_event, list_events

# Fake dataset of friendly replies (mini Gemini-like)
friendly_dataset = {
    "hello": ["Hey there! 👋", "Hello! How’s your day? 😊", "Hi! Ready to chat? 🤖"],
    "how are you": ["I’m doing great, thanks! How about you? 😄", "Feeling awesome today 🚀", "I’m good! Always happy to help."],
    "joke": [
        "Why don’t programmers like nature? Too many bugs 🐞😂",
        "Why did the computer go to the doctor? It caught a virus! 🦠",
        "My code never has bugs… just random features 😎"
    ],
    "bye": ["Goodbye! 👋", "See you later!", "Take care!"]
}

def generate_smalltalk(user_input: str):
    msg = user_input.lower()

    for key, replies in friendly_dataset.items():
        if key in msg:
            return random.choice(replies)

    # default random replies
    fallback = [
        "Hmm 🤔 interesting! Tell me more.",
        "I’m still learning, but that sounds cool!",
        "Can you explain a bit more?",
        "I love chatting with you 😄"
    ]
    return random.choice(fallback)

def agent_reply(user_input: str):
    intent, data = detect_intent(user_input)

    # Tool usage
    if intent == "add_task":
        add_task(user_input)
        return "✅ Task added successfully!"
    if intent == "list_tasks":
        return f"📝 Your tasks: {list_tasks()}"
    if intent == "weather":
        return get_weather(data)
    if intent == "add_event":
        return add_event(user_input)
    if intent == "list_events":
        return list_events()

    # Friendly chat
    return generate_smalltalk(user_input)
