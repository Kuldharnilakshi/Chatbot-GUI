# chatbot_gui_styled.py
import tkinter as tk
from tkinter import scrolledtext, ttk
from ttkthemes import ThemedTk
from google import genai
from config import GEMINI_API_KEY

# Initialize Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)
chat_history = ""

# Send message function
def send_message():
    global chat_history
    user_input = user_entry.get()
    if not user_input.strip():
        return

    chat_display.config(state='normal')
    chat_display.insert(tk.END, f"You: {user_input}\n", "user")
    chat_display.config(state='disabled')
    chat_display.see(tk.END)

    chat_history += f"You: {user_input}\nChatbot: "

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=chat_history
        )
        answer = response.text.strip()

        chat_display.config(state='normal')
        chat_display.insert(tk.END, f"Chatbot: {answer}\n", "bot")
        chat_display.config(state='disabled')
        chat_display.see(tk.END)

        chat_history += answer + "\n"

    except Exception as e:
        chat_display.config(state='normal')
        chat_display.insert(tk.END, f"Chatbot: Error: {e}\n", "error")
        chat_display.config(state='disabled')
        chat_display.see(tk.END)

    user_entry.delete(0, tk.END)

# Create themed window
root = ThemedTk(theme="arc")  # nice modern theme
root.title("🎨 Gemini Chatbot")
root.geometry("600x700")
root.configure(bg="#2C3E50")  # dark blue background

# Chat display
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', bg="#1E1E1E", fg="#ECF0F1", font=("Helvetica", 12))
chat_display.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)

# Tag styles
chat_display.tag_config("user", foreground="#00BFFF")     # bright blue for user
chat_display.tag_config("bot", foreground="#7FFF00")      # green for bot
chat_display.tag_config("error", foreground="#FF4500")    # red for errors

# Bottom frame for entry + button
bottom_frame = tk.Frame(root, bg="#34495E")
bottom_frame.pack(fill=tk.X, padx=10, pady=10)

user_entry = tk.Entry(bottom_frame, font=("Helvetica", 14), bg="#ECF0F1")
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,10))
user_entry.bind("<Return>", lambda event: send_message())

send_button = ttk.Button(bottom_frame, text="Send", command=send_message)
send_button.pack(side=tk.RIGHT)

root.mainloop()
