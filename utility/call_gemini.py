import google.generativeai as genai
from google.api_core import exceptions
from utility.debug_print import debug_print
from utility.print_response import print_response



def call_gemini(messages: list,
                system_prompt: str,
                model: str,
                debug: bool = False) -> None:
    """
    Call the Google Gemini API to query the model. Print the response content.

    :param messages: input message in the Gemini API format.
    :param system_prompt: The system prompt to guide the model's behavior.
    :param model: Gemini model.
    :param debug: Debug flag.
    """

    try:
        # debug print
        if debug:
            debug_print(messages=messages, system_prompt=system_prompt, model=model)

        # define Gemini instance
        model_instance = genai.GenerativeModel(model_name=model,
                                               system_instruction=system_prompt)

        # call Gemini
        response = model_instance.generate_content(contents=messages,
                                                   stream=True)

        # print Gemini response
        print_response(response=response)


    except exceptions.GoogleAPICallError as e:
        print(f"!!! ERROR: A Google API error occurred: {e.message}")
    except Exception as e:
        print(f"!!! ERROR: An unexpected error occurred: {e}")