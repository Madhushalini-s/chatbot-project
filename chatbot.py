import tkinter as tk
from tkinter import scrolledtext

# ---------------- Chatbot Logic ----------------
def get_response(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "Hi 👋 I'm your Study Assistant!"

    elif "dijkstra" in user_input:
        return ("Dijkstra Algorithm:\n"
                "- Finds shortest path\n"
                "- Uses greedy approach")

    elif "bfs" in user_input:
        return "BFS uses Queue (level-wise traversal)"

    elif "dfs" in user_input:
        return "DFS uses Stack/Recursion"

    elif "bye" in user_input:
        return "Goodbye 👋"

    else:
        return "Try asking about algorithms!"

# ---------------- Send Function ----------------
def send():
    user_text = entry.get().strip()

    if user_text == "":
        return

    # User message (RIGHT)
    chat_window.insert(tk.END, "You: " + user_text + "\n", "right")

    # Bot reply (LEFT)
    bot_reply = get_response(user_text)
    chat_window.insert(tk.END, "Bot: " + bot_reply + "\n\n", "left")

    chat_window.yview(tk.END)
    entry.delete(0, tk.END)

# ---------------- UI Setup ----------------
window = tk.Tk()
window.title("Chatbot")
window.geometry("500x550")
window.configure(bg="#121212")

chat_window = scrolledtext.ScrolledText(
    window, wrap=tk.WORD, font=("Arial", 11)
)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

chat_window.config(bg="#1e1e1e", fg="white", insertbackground="white")

# ✅ Alignment + Colors (SAFE METHOD)
chat_window.tag_config("right", justify='right', foreground="#4fc3f7")
chat_window.tag_config("left", justify='left', foreground="#a5d6a7")

entry = tk.Entry(window, font=("Arial", 12),
                 bg="#2a2a2a", fg="white",
                 insertbackground="white")
entry.pack(fill=tk.X, padx=10, pady=10)

send_button = tk.Button(window, text="Send",
                        command=send,
                        bg="#007acc", fg="white")
send_button.pack()

window.bind("<Return>", lambda event: send())

window.mainloop()