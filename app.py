import streamlit as st
import google.generativeai as genai
from utility.load_key import load_key

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Gemini Assistant",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="auto",
)

# --- GEMINI API CALL ---
# This function is now more robust, handling the full chat history.
def get_gemini_response_stream(chat_history: list, model: str, system_prompt: str):
    """
    Calls the Google Gemini API with the full chat history and yields the streaming response.
    """
    try:
        model_instance = genai.GenerativeModel(
            model_name=model,
            system_instruction=system_prompt
        )
        response = model_instance.generate_content(
            contents=chat_history,
            stream=True
        )
        for chunk in response:
            if chunk.text:
                yield chunk.text
    except Exception as e:
        yield f"An error occurred: {e}"

# --- SIDEBAR ---
with st.sidebar:
    st.title("⚙️ Settings")
    
    # API Key Loading
    try:
        load_key()
        st.success("API key loaded successfully!")
    except SystemExit as e:
        st.error(str(e))
        st.stop()

    # Model Selection
    selected_model = st.selectbox(
        "Select a Model",
        ["gemini-1.5-flash", "gemini-1.5-pro", "gemini-1.0-pro"],
        key="selected_model"
    )
    
    # System Prompt
    st.subheader("System Prompt")
    try:
        initial_prompt = open("./prompts/system_prompt.txt", "r").read()
    except FileNotFoundError:
        initial_prompt = "You are a helpful assistant."

    system_prompt = st.text_area(
        "Edit the bot's personality and instructions here:",
        initial_prompt,
        height=200,
        key="system_prompt"
    )
    
    # Clear Chat Button
    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.success("Chat history cleared!")

# --- MAIN CHAT INTERFACE ---
st.title("🤖 Gemini Assistant")
st.write("A professional and modern chat interface.")

# Initialize chat history in session state if it doesn't exist
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display past messages from the chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["parts"][0])

# The main chat input box, docked at the bottom
if prompt := st.chat_input("What's on your mind?"):
    # Add user's message to the chat history and display it
    st.session_state.messages.append({"role": "user", "parts": [prompt]})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display the assistant's response
    with st.chat_message("assistant"):
        # Use a spinner to show the bot is "thinking"
        with st.spinner("Thinking..."):
            # Get the streaming response from the API
            response_stream = get_gemini_response_stream(
                chat_history=st.session_state.messages,
                model=selected_model,
                system_prompt=system_prompt
            )
            # Write the streaming response to the page
            full_response = st.write_stream(response_stream)

    # Add the assistant's full response to the chat history
    st.session_state.messages.append({"role": "model", "parts": [full_response]})