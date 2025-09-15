import os
import google.generativeai as genai
from dotenv import load_dotenv
from utility.check_key import check_key


def load_key(debug: bool = False) -> None:
    """
    Loads the Google API key from the .env file and configures the genai library.

    :param debug: Debug flag.
    """

    # load key from .env file
    load_dotenv(override=True)
    api_key = os.getenv('GOOGLE_API_KEY')

    # check API key
    check_key(api_key=api_key,
              debug=debug)

    # configure the generativeai library
    genai.configure(api_key=api_key)