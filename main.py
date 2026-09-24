import os
from dotenv import load_dotenv
from groq import Groq


# Load environment variables
load_dotenv()


# Get API key from .env file
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: GROQ_API_KEY is not set.")
    print("Please add your API key to the .env file.")
    exit()


# Create Groq client
client = Groq(api_key=api_key)


# Conversation history
conversation = [
    {
        "role": "system",
        "content": "You are a helpful and friendly AI assistant."
    }
]


def get_response(user_message):

    # Add user's message to conversation
    conversation.append({
        "role": "user",
        "content": user_message
    })

    try:
        # Send message to Groq API
        response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=conversation,
    temperature=0.7,
    max_tokens=500
)

        # Get AI response
        ai_message = response.choices[0].message.content

        # Save AI response in conversation history
        conversation.append({
            "role": "assistant",
            "content": ai_message
        })

        return ai_message

    except Exception as e:
        # Show the actual error
        return f"Error: {e}"


def main():

    print("=" * 50)
    print("              AI CHATBOT")
    print("       Python + Groq + Llama 3.3")
    print("=" * 50)

    print("Type 'exit' to stop the chatbot.")
    print()

    while True:

        # Get user input
        user_input = input("You: ").strip()

        # Check for empty input
        if not user_input:
            print("Please enter a message.")
            continue

        # Exit chatbot
        if user_input.lower() == "exit":
            print("Bot: Goodbye! Have a great day.")
            break

        # Get AI response
        response = get_response(user_input)

        # Display AI response
        print("Bot:", response)
        print()


# Start the program
if __name__ == "__main__":
    main()