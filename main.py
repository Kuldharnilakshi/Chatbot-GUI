# main.py
from google import genai
from config import GEMINI_API_KEY

# Initialize the client with your API key
client = genai.Client(api_key=GEMINI_API_KEY)

print("Gemini Chatbot: Hi! Type 'bye' to exit.")

chat_history = ""  # We'll store chat history as text

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("Gemini Chatbot: Goodbye! 👋")
        break

    # Append the user text to our chat history string
    chat_history += f"You: {user_input}\nChatbot: "

    try:
        # Send the full text (history + user line) in `contents`
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=chat_history
        )

        # Get the generated text reply
        answer = response.text.strip()
        print("Gemini Chatbot:", answer)

        # Append assistant reply back to history
        chat_history += answer + "\n"

    except Exception as e:
        print("Gemini Chatbot: Sorry, something went wrong.")
        print("Error:", e)
