import ollama

conversation = [
    {
        "role": "system",
        "content": """
        You are Nova, a friendly AI assistant.

        Keep responses conversational.
        Do not use bullet points unless necessary.
        Speak naturally.
        """
    }
]


def ask_ai(user_message):
    conversation.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = ollama.chat(
        model="qwen3:8b",
        messages=conversation
    )

    assistant_reply = response["message"]["content"]

    conversation.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    return assistant_reply