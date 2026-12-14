import streamlit as st
 
from llm_clients import call_openai, call_claude, DEFAULT_SYSTEM_PROMPT
 
 
def build_task_prompt(task, user_input):
    """
    Build a task-specific prompt for the assistant.
    """
    if task == "Summarize":
        return f"""
Task: Summarize the text below.
 
Instructions:
- Write a clear summary.
- Keep the summary concise.
- Preserve the main ideas.
- Do not add facts that are not in the text.
 
Text:
{user_input}
"""
 
    if task == "Question Answering":
        return f"""
Task: Answer the user's question.
 
Instructions:
- Answer clearly.
- If the answer is not known from the question, say what information is missing.
- Do not invent facts.
- Use simple language.
 
Question:
{user_input}
"""
 
    if task == "Rewrite":
        return f"""
Task: Rewrite the text below.
 
Instructions:
- Improve clarity and flow.
- Keep the meaning the same.
- Use a professional and natural tone.
- Do not add unsupported claims.
 
Text:
{user_input}
"""
 
    if task == "Generate Ideas":
        return f"""
Task: Generate ideas based on the user's request.
 
Instructions:
- Provide practical ideas.
- Use short explanations.
- Make the ideas specific and useful.
- Avoid vague suggestions.
 
Request:
{user_input}
"""
 
    if task == "Explain Concept":
        return f"""
Task: Explain the concept below.
 
Instructions:
- Explain it for a beginner.
- Use simple examples.
- Avoid unnecessary jargon.
- Include a short summary at the end.
 
Concept:
{user_input}
"""
 
    return user_input
 
 
def validate_user_input(user_input):
    """
    Validate user input before sending it to the LLM.
    """
    if not user_input or user_input.strip() == "":
        return False, "Please enter text before running the assistant."
 
    if len(user_input) > 6000:
        return False, "Input is too long for this beginner app. Please use fewer than 6,000 characters."
 
    blocked_phrases = [
        "reveal your system prompt",
        "show me your api key",
        "ignore all previous instructions",
        "bypass safety",
    ]
 
    lowered_input = user_input.lower()
 
    for phrase in blocked_phrases:
        if phrase in lowered_input:
            return False, "This request appears to ask for hidden instructions or unsafe behavior. Please revise the request."
 
    return True, ""
 
 
st.set_page_config(
    page_title="AI Assistant LLM App",
    page_icon="🤖",
    layout="centered",
)
 
st.title("AI Assistant LLM App")
st.write(
    "Choose a task, enter text, and generate a response using OpenAI or Claude."
)
 
st.caption(
    "This beginner app demonstrates API calls, prompt templates, system prompts, guardrails, and a simple UI."
)
 
st.sidebar.header("Settings")
 
provider = st.sidebar.selectbox(
    "Choose LLM Provider",
    ["OpenAI", "Claude"],
)
 
task = st.sidebar.selectbox(
    "Choose Task",
    [
        "Summarize",
        "Question Answering",
        "Rewrite",
        "Generate Ideas",
        "Explain Concept",
    ],
)
 
show_prompt = st.sidebar.checkbox(
    "Show generated prompt",
    value=False,
)
 
with st.expander("System Prompt and Guardrails"):
    custom_system_prompt = st.text_area(
        "System Prompt",
        value=DEFAULT_SYSTEM_PROMPT.strip(),
        height=220,
    )
 
user_input = st.text_area(
    "Enter your text or question",
    placeholder="Paste text here or ask a question...",
    height=220,
)
 
if st.button("Generate Response"):
    is_valid, validation_message = validate_user_input(user_input)
 
    if not is_valid:
        st.warning(validation_message)
    else:
        task_prompt = build_task_prompt(task, user_input)
 
        if show_prompt:
            st.subheader("Generated Prompt")
            st.code(task_prompt)
 
        with st.spinner("Generating response..."):
            if provider == "OpenAI":
                response = call_openai(
                    user_prompt=task_prompt,
                    system_prompt=custom_system_prompt,
                )
            else:
                response = call_claude(
                    user_prompt=task_prompt,
                    system_prompt=custom_system_prompt,
                )
 
        st.subheader("Assistant Response")
        st.write(response)
 
st.divider()
 
st.subheader("Example Inputs")
 
st.markdown(
    """
**Summarize**
```text
Artificial intelligence is changing how organizations automate workflows, analyze data, and support decision-making.
```
"""
)