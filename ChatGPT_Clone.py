"""Welcome to the ChatGPT Clone project. When it was introduced, ChatGPT took the world by storm. Suddenly,
AI was available to everyone. In this project, we'll use the OpenAI API to create our own version of ChatGPT
and get a first impression of what's possible with their API.

The headers for the API request are required to authenticate yourself to the API to ensure that your request will
be processed. The app takes this API key in the header of the API request. Let's set it up next."""

import os
import requests

api_key = os.getenv("MIMO_OPENAI_API_KEY")
url = "https://ai.mimo.org/v1/openai/message"
headers = {
  "api-key": api_key
}

def send_message(user_message, thread_id):
    body = {"message": user_message}
    if thread_id:
        body["threadId"] = thread_id
    response = requests.post(url, headers=headers, json=body)
    return response.json()

current_thread_id = None

print("Welcome! Type your message and press Enter to send.")
print("Type 'exit' to end the program")
print("Type 'new' to switch conversation thread.")
print("Starting a new thread for you.\n")

threads = []
while True:
    user_message = input("You: ")
    if user_message.lower() == "exit":
        break
    elif user_message.lower() == "new":
        current_thread_id = None
        print("You are about to start a new thread")
        print(threads)
        continue
    response_data = send_message(user_message, current_thread_id)
    latest_message = response_data.get("response")
    current_thread_id = response_data.get("threadId")
    threads.append(current_thread_id)
    print(f"GPT: {latest_message}")
