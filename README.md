# Celebrity Mimic Chatbot

Chat with AI-powered versions of your favorite celebrities.

## Introduction

This project is a command-line chatbot that lets you interact with an AI mimicking a celebrity of your choice. Using LangChain and a Hugging Face model, the application dynamically adopts the persona of a famous personality, creating an engaging and entertaining chat experience. You can switch between celebrities, and your conversations are saved for later viewing.

## Installation

To set up and run this project on your local machine, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Crashlar/celebrity-mimic-chatbot.git
    cd the-celebrity-mimic-chatbot
    ```

2.  **Create a virtual environment:**
    It's recommended to use a virtual environment to manage dependencies.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    Install the required Python packages from `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a file named `.env` in the root directory of the project. This file will hold your Hugging Face API token.
    ```
    HUGGINGFACEHUB_API_TOKEN="your_hugging_face_api_token_here"
    ```
    Replace `"your_hugging_face_api_token_here"` with your actual token from Hugging Face.

## Usage

To start the chatbot, run the `start_app.py` script:

```bash
python start_app.py
```

-   The application will prompt you to enter the name of a celebrity you want to chat with.
-   Start chatting!
-   To switch to another celebrity, type `new celebrity`.
-   To end the chat, type `exit`. Your chat history will be saved in a `.txt` file in the project directory.

## Features

-   **Interactive Chat:** Engage in real-time conversations with an AI.
-   **Dynamic Personas:** The chatbot adopts the persona of various celebrities.
-   **Extensible Personas:** Easily add new celebrities and their personas in `find_celebrity.py`.
-   **Chat History:** Automatically saves your conversation to a text file when you exit.
-   **Command-line Interface:** Simple and easy-to-use interface.

## How It's Useful

This project serves as a practical example of how to build an interactive chatbot using modern AI tools. It demonstrates:
-   **LangChain Framework:** How to use LangChain for structuring conversational AI and managing prompts.
-   **Hugging Face Models:** Integration with Hugging Face for powerful language model capabilities.
-   **Persona-based AI:** A simple approach to giving your AI a specific character or personality.
-   **State Management:** The `FanZone` class manages the conversation history and the current celebrity persona.

It's a great starting point for anyone interested in building more complex conversational AI applications.

## Contributing

Contributions are welcome! If you have ideas for new features or improvements, please follow these steps:

1.  Fork the repository.
2.  Create a new branch (`git checkout -b feature/your-feature-name`).
3.  Make your changes.
4.  Commit your changes (`git commit -m 'Add some feature'`).
5.  Push to the branch (`git push origin feature/your-feature-name`).
6.  Open a Pull Request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
