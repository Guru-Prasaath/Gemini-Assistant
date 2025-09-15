

# 🤖 Gemini Chatbot - A Modern Web App Boilerplate

This project provides a professional, modern, and customizable web interface for interacting with Google's Gemini family of models. Built with Python and Streamlit, it features persistent chat history, a settings sidebar, and a clean, user-friendly design. It's an excellent starting point for building your own sophisticated AI chat applications.

### Preview

\!([https://i.imgur.com/7b32c81.png](https://www.google.com/search?q=https://i.imgur.com/7b32c81.png))
*The interface features a clean main chat window with a settings sidebar on the left for model selection and system prompt customization.*

-----

## ✨ Features

  - **Interactive Web UI:** A polished and intuitive chat interface built with Streamlit.
  - **Real-time Streaming:** Responses from the Gemini API are streamed in real-time for a dynamic user experience.
  - **Persistent Chat History:** The application remembers the entire conversation within a session.
  - **Customizable Personality:** A collapsible sidebar allows you to edit the system prompt on the fly, instantly changing the chatbot's behavior and personality.
  - **Model Selection:** Easily switch between different Gemini models (e.g., 1.5 Flash, 1.5 Pro) via a dropdown menu in the sidebar.
  - **Clean & Neat Interface:** Settings are kept in a sidebar to provide a distraction-free chat area.
  - **Modular Codebase:** The backend logic (API calls, prompts) is separated into a `utility` directory, making the project easy to understand and extend.

-----

## 📂 Project Structure

```
Gemini-boilerplate/
├── prompts/
│   └── system_prompt.txt         # Default system prompt
├── utility/
│   ├── build_messages.py         # Builds messages for the API
│   ├── load_key.py               # Loads the API key from .env
│   └── __init__.py
├── .env                            # Environment file for your API key (you create this)
├── .gitignore                      # Git ignore file
├── app.py                          # The main Streamlit web application script
├── README.md                       # This file
└── requirements.txt                # List of Python dependencies
```

*(Note: Some utility files from the CLI version are no longer used by `app.py` but are kept for reference.)*

-----

## 🚀 Getting Started

Follow these steps to set up and run the project on your local machine.

### 1\. Prerequisites

  - Python 3.9 or higher.
  - A Google API Key. You can get one from [Google AI Studio](https://aistudio.google.com/app/apikey).

### 2\. Setup

**A. Clone or Download the Project**
Ensure you have all the project files in a local directory.

**B. Create the Environment File**
Create a new file named `.env` in the root of your project directory. Add your Google API key to this file:

```
GOOGLE_API_KEY=your-api-key-here
```

Replace `your-api-key-here` with your actual key.

**C. Install Dependencies**
Create a `requirements.txt` file with the following content:

```
streamlit
google-generativeai
python-dotenv
```

Then, open your terminal in the project directory and install the packages using pip:

```bash
pip install -r requirements.txt
```

### 3\. Running the Web Application

To launch the web application, run the following command in your terminal:

```bash
streamlit run app.py
```

If you are on Windows and the command above isn't found, use this more reliable alternative:

```bash
python -m streamlit run app.py
```

A new tab should automatically open in your web browser, loading the chat application.

-----

## 🔧 How to Use

  - **Chat:** Type your message in the input box at the bottom and press Enter.
  - **Customize:** Open the sidebar on the left to change the AI model or edit the system prompt to alter the chatbot's behavior.
  - **Clear History:** Click the "Clear Chat History" button in the sidebar to start a new conversation.

-----

## ⚠️ Troubleshooting

  - **`No API key was found...` Error:** Ensure your `.env` file is in the project's root directory and the variable is named exactly `GOOGLE_API_KEY`.
  - **`streamlit: The term 'streamlit' is not recognized...` (Windows):** This means your Python Scripts folder is not in your system's PATH. Use the `python -m streamlit run app.py` command instead.
  - **File Not Found Errors:** Make sure the `prompts/system_prompt.txt` file exists, as the application reads it on startup.

## 📄 License

This project is open-source and available under the MIT License.