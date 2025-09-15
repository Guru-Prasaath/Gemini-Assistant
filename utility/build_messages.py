def build_messages(user_prompt: str) -> list:
    """
    Builds the Gemini API message structure.

    :param user_prompt: user prompt.

    :return messages list.
    """
    
    messages = [
        {"role": "user", "parts": [user_prompt]}
    ]

    return messages