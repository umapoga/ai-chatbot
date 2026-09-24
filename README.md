# AI Chatbot with Python & Groq API

A conversational AI chatbot built using **Python** and the **Groq API**. The chatbot uses an LLM to generate responses and maintains conversation history throughout the session.

## Features

* Real-time text-based conversation
* AI-powered responses using Groq API
* Conversation history during the session
* Input validation for empty messages
* Exit command to end the conversation
* Secure API key management using `.env`
* Error handling for API connection issues

## Technologies Used

* Python
* Groq API
* Large Language Model (LLM)
* python-dotenv
* Git & GitHub

## Project Structure

```text
ai-chatbot/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## How It Works

1. The user enters a message in the terminal.
2. Python receives the input and adds it to the conversation history.
3. The message history is sent to the Groq API.
4. The selected LLM processes the conversation.
5. The generated response is returned to the Python application.
6. The response is displayed in the terminal.
7. The conversation continues until the user enters `exit`.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/umapoga/ai-chatbot.git
```

### 2. Open the project folder

```bash
cd ai-chatbot
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a file named `.env` in the project folder and add your Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

**Never share or upload your API key to GitHub.**

### 5. Run the chatbot

```bash
python main.py
```

## Example

```text
==================================================
              AI CHATBOT
       Python + Groq + GPT-OSS 120B
==================================================
Type 'exit' to stop the chatbot.

You: Hello
Bot: Hello! How can I help you today?

You: What is Python?
Bot: Python is a high-level programming language...

You: exit
Bot: Goodbye! Have a great day.
```

## Security

The API key is stored in a `.env` file and excluded from Git tracking using `.gitignore`.

The `.env` file should never be committed or pushed to GitHub.

## Future Improvements

* Web-based chatbot interface
* Voice input and output
* Persistent conversation history
* Chat export functionality
* User interface with HTML and CSS
* Deployment as a web application

## Author

**Uma Maheswari**

GitHub: https://github.com/umapoga

LinkedIn: https://www.linkedin.com/in/uma-maheswari-papannagari-2307652b9

---

⭐ If you found this project useful, feel free to explore the repository.
