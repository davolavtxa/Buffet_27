# Type "pip install sklearn" into the terminal
import json
import random
import joblib
from datetime import datetime
import requests


model = joblib.load("./intents.pkl")

with open("./intents.json")as file:
    data =json.load(file)["intents"]

def get_response(tag):
    responses = []
    for intent in data:
        if intent["tag"] == tag:
            responses = intent
            break
    response = random.choice(responses["responses"])
    return response
print ("Hi im Jenson Huang and I was dating a spy")


last_taged = None

while True:
    user_input = input ("You: ")

    if user_input == "power off":
        print ("Goodbye")
        break

    predicted_tag = model.predict([user_input])[0]
    if predicted_tag == "more":
        predicted_tag = last_tag


    output_response = get_response(predicted_tag)
    last_tag = predicted_tag

    print ("Jenson Huang: " + output_response)
