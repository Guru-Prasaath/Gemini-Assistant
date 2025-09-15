def debug_print(messages: list, system_prompt: str, model: str) -> None:
    """
    Prints the system prompt, user prompt, and the model being used for debugging.

    :param messages: A list of message dictionaries for the Gemini API.
    :param system_prompt: The system prompt string.
    :param model: The name of the model being used (e.g., 'gemini-1.5-flash').
    """
    
    # Extract user prompt from the messages structure
    user_prompt = next((msg['parts'][0] for msg in messages if msg['role'] == 'user'), None)

    # print system and user prompts
    print(f"\n--> DEBUG: \n\n├── System prompt: {system_prompt}\n├── User prompt: {user_prompt}\n├── Model: {model}")