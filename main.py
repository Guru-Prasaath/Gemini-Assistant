import argparse
from utility.load_key import load_key
from utility.display_init_terminal import display_init_terminal
from utility.read_prompt import read_prompt
from utility.build_messages import build_messages
from utility.call_gemini import call_gemini

def main(system_prompt_path: str, model: str) -> None:

    # load API key from .env file and configure the genai library
    load_key(debug=True)

    # load the welcome print
    display_init_terminal()

    # read the system prompt from the specified file
    system_prompt = read_prompt(file_path=system_prompt_path)
                                                                                       
    # build the message for the Gemini API
    messages = build_messages(
        user_prompt=input(">>> ")
    )

    # call Gemini API
    call_gemini(messages=messages, 
                system_prompt=system_prompt,
                model=model, 
                debug=True)


if __name__ == "__main__":
    # set up argument parser
    parser = argparse.ArgumentParser(description="Run Gemini with specified prompts and model.")
    
    # define command-line arguments
    parser.add_argument('--system_prompt', '--sp', type=str, required=True, 
                        help="Path to the system prompt text file.")
    parser.add_argument('--model', '--m', type=str, required=True, 
                        help="The model string to use (e.g., 'gemini-1.5-flash').")
    
    # parse the arguments
    args = parser.parse_args()

    # run the main function with the parsed arguments
    main(system_prompt_path=args.system_prompt, 
         model=args.model)