# AI Assistant LLM App
 
This project is a beginner-friendly AI assistant built with Streamlit and LLM APIs.
 
The app allows users to choose a task, enter text, and generate a response using OpenAI or Claude.
 
## Features
 
- OpenAI API support
- Claude API support
- Task-specific prompt templates
- System prompt and guardrails
- Summarization
- Question answering
- Rewriting
- Idea generation
- Concept explanation
- Simple Streamlit interface
 
## Project Structure
 
```text
ai-assistant-llm-app/
│
├── outputs/
├── prompts/
├── app.py
├── llm_clients.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
Setup
Install dependencies:

pip install -r requirements.txt
Create a .env file:

OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here
You only need the key for the provider you plan to use.

Run the App
streamlit run app.py
Tasks Supported
The app supports:

Summarize

Question Answering

Rewrite

Generate Ideas

Explain Concept

Guardrails
The app includes basic guardrails:

Blocks empty input

Limits very long input

Adds a system prompt with behavior rules

Blocks common attempts to reveal hidden instructions or API keys

Encourages clear and safe responses

Example Inputs
Summarization:

Artificial intelligence is changing how businesses automate work and support decision-making.
Question answering:

What is the difference between machine learning and deep learning?
Rewriting:

Please find attached the file you asked for.

Skills Practiced
LLM API usage

Prompt design

System prompts

Basic guardrails

Streamlit app development

Environment variable management

OpenAI API integration

Claude API integration

GitHub project documentation

Future Improvements
Add chat history

Add streaming responses

Add document upload

Add RAG with vector search

Add user authentication

Add response logging controls

Add deployment to Streamlit Cloud

Add FastAPI backend

---
 
# Part 22: Final Project Structure
 
Your final project should look like this:
 
```text
ai-assistant-llm-app/
│
├── outputs/
├── prompts/
├── app.py
├── llm_clients.py
├── README.md
├── requirements.txt
├── .env.example
├── .env
└── .gitignore