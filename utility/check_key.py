import sys

def check_key(api_key: str,
              debug: bool) -> None:
    """
    Checks the validity of the API key.

    :param api_key: The API key to validate.
    :param debug: Debug flag.
    """

    if not api_key:
        print("!!! ERROR: No API key was found. Please check the .env file and make sure the API key is specified as 'GOOGLE_API_KEY=...'")
        sys.exit(1)
    elif api_key.strip() != api_key:
        print("!!! ERROR: API key was found, but it looks like it might have space or tab characters at the start or end. Please remove them.")
        sys.exit(1)
    else:
        if debug:
            print("--> DEBUG: API key found and configured!")