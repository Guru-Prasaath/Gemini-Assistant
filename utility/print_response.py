def print_response(response):
    """
    Print Gemini response with typewriter effect

    :param response: Google Gemini Stream object
    """

    print("\n>>> ", end='')

    for chunk in response:
        content = chunk.text or ''
        print(content, end='', flush=True)  # print each chunk as it arrives