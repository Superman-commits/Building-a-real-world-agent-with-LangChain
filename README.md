# Building a real world agent with LangChain

    A simple project demonstrating an AI Agent that reads text from a Web URL and replies to the set of inputs provided.

## Approach

1. Create a system prompt that defines what persona the AI model will be taking within the /prompts directory

2. Define a tool for reading text from a given Web URL within the /tools directory

3. Define a model with the desired parameters within the /config directory to handle all this context and logic

4. Create a checkpoint to save and persist conversational history within the /memory directory

5. Create an AI agent and wire it to the system prompt, tool, model and memory within the /agent directory

6. Invoke the AI Agent and print the result in the main.py file in the project root directory

## Setup

1. Clone the git repository:

    git clone https://github.com/Superman-commits/Building-a-real-world-agent-with-LangChain.git

2. Install the python dependencies for this project:

    pip install -r requirements.txt

3. Set up a Gemini API Key by signing into Google AI Studio, creating a project and a API key. Copy and paste that API Key in the .env file. Look at the .env.example file to understand the file structure.

4. Run the project with this command in the VS Code terminal:

    python main.py

5. It takes some time for the AI model to respond to the input given in the main.py file currently, the result is shown in the terminal.

6. You can experiment with this by changing the inputs.