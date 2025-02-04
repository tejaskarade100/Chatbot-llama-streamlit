import streamlit as st
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import streamlit.components.v1 as components

# Set page configuration
st.set_page_config(page_title="AI ChatBot", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for styling
st.markdown("""
<style>
/* Main container */
.main {
    max-width: 800px;
    margin: 0 auto;
    padding: 20px;
    height: 100vh;
    display: flex;
    flex-direction: column;
}

/* Chat container */
.chat-container {
    flex: 1;
    overflow-y: auto;
    padding: 20px;
    background-color: #f5f5f5;
    border-radius: 10px;
    margin-bottom: 80px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

/* Message container */
.message-container {
    display: flex;
    margin-bottom: 15px;
}

/* User message */
.user-message {
    background-color: #DCF8C6; /* WhatsApp green */
    color: #000;
    padding: 10px 15px;
    border-radius: 10px 10px 0 10px;
    margin-left: auto;
    max-width: 70%;
    box-shadow: 0 1px 2px rgba(0,0,0,0.1);
}

/* Bot message */
.bot-message {
    background-color: #FFFFFF; /* WhatsApp white */
    color: #000;
    padding: 10px 15px;
    border-radius: 10px 10px 10px 0;
    margin-right: auto;
    max-width: 70%;
    box-shadow: 0 1px 2px rgba(0,0,0,0.1);
}

/* Input container */
.input-container {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    background-color: white;
    padding: 15px;
    box-shadow: 0 -2px 4px rgba(0,0,0,0.1);
    z-index: 1000;
    max-width: 800px;
    margin: 0 auto;
}

/* Text input */
.stTextInput>div>div>input {
    border-radius: 20px;
    padding: 10px 15px;
    border: 1px solid #ddd;
    box-shadow: none;
    width: calc(100% - 100px);
}

/* Submit button */
.stButton>button {
    border-radius: 20px;
    padding: 10px 20px;
    background-color: #25D366; /* WhatsApp green */
    color: white;
    border: none;
    box-shadow: none;
    transition: background-color 0.3s;
    margin-left: 10px;
}

.stButton>button:hover {
    background-color: #128C7E; /* Darker WhatsApp green */
}
</style>
""", unsafe_allow_html=True)

# Chat prompt template
template = """
Answer the question below.

Here is the conversation history: {context}

Question: {question}

Answer:
"""

# Load model
model = OllamaLLM(model="llama3.2:1b")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "context" not in st.session_state:
    st.session_state.context = ""

st.title("AI ChatBot")

# Display chat messages
st.markdown('<div class="chat-container">', unsafe_allow_html=True)
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f'<div class="message-container"><div class="user-message">{message["content"]}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="message-container"><div class="bot-message">{message["content"]}</div></div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Chat input
input_placeholder = st.empty()

# Create a container for the input field
with input_placeholder.container():
    # Create a form for handling the Enter key press
    with st.form(key="chat_form", clear_on_submit=True):
        col1, col2 = st.columns([6, 1])
        with col1:
            user_input = st.text_input(
                "Message",
                placeholder="Type your message here...",
                label_visibility="collapsed",
                key="user_input"  # Bind to session state
            )
        with col2:
            submit_button = st.form_submit_button("Send", use_container_width=True)

        if submit_button and user_input:
            # Add user message to chat
            st.session_state.messages.append({"role": "user", "content": user_input})
            
            # Get bot response
            result = chain.invoke({"context": st.session_state.context, "question": user_input})
            
            # Add bot response to chat
            st.session_state.messages.append({"role": "assistant", "content": result})
            
            # Update conversation context
            st.session_state.context += f"\nUser: {user_input}\nAI: {result}"
            
            # Rerun to update the chat display
            st.rerun()

# Add JavaScript for auto-scroll and Enter key functionality
components.html(
    """
    <script>
    // Auto-scroll to the bottom of the chat
    const chatContainer = document.querySelector('.chat-container');
    chatContainer.scrollTop = chatContainer.scrollHeight;

    // Handle Enter key press
    const inputField = document.querySelector('.stTextInput input');
    inputField.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            document.querySelector('.stButton button').click();
        }
    });
    </script>
    """,
    height=0,
)