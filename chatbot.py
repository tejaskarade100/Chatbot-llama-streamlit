import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# Chat prompt template
template = """
Answer the question below.

Here is the conversation history: {context}

Question: {question}

Answer:
"""

# Load model
model = OllamaLLM(model="llama3")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# Initialize session state to store conversation history
if "context" not in st.session_state:
    st.session_state["context"] = ""

st.title("AI ChatBot")

# Input form for user queries
user_input = st.text_input("You: ", placeholder="Type your message here...")

# Handle conversation
if user_input:
    result = chain.invoke({"context": st.session_state["context"], "question": user_input})
    # Display bot response
    st.write(f"Bot: {result}")

    # Update conversation context in session state
    st.session_state["context"] += f"\nUser: {user_input}\nAI: {result}"

# Display conversation history (optional)
with st.expander("Conversation History"):
    st.write(st.session_state["context"])
