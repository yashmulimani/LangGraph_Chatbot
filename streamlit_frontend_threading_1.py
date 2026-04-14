import streamlit as st
from langgraph_backend import workflow
from langchain_core.messages import HumanMessage    
import uuid  

# Utitlity function

def generate_thread_id():
    return str(uuid.uuid4())

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(st.session_state['thread_id'])       # adding the new thread_id to the chat_threads
    st.session_state['message_history'] = []

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
    state = workflow.get_state(
        config={"configurable": {"thread_id": thread_id}}
    )
    if state and state.values and "messages" in state.values:
        return state.values["messages"]
    return [] 

# Session Setup

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

# chat_threads is the list which will store all the thread ids of all the conversations  
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = []

# coz after the first open of the chatbot we have to add the first generated thread_id to the chat_threads list
add_thread(st.session_state['thread_id'])

# Sidebar UI

st.title("LangGraph ChatBot")

if st.sidebar.button("New Chat"):
    reset_chat()

st.sidebar.header("My conversations")

for thread_id in st.session_state['chat_threads']:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)

        temp_messages = []

        for message in messages:
            if isinstance(message, HumanMessage):
                role = 'user'
            else:
                role = 'assistant'
            temp_messages.append({'role': role, 'content': message.content})    
            
        st.session_state["message_history"] = temp_messages

# Main UI

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.markdown(message['content']) 

user_input = st.chat_input("Types here....")

if user_input:

    st.session_state['message_history'].append({'role':'user', 'content':user_input})
    with st.chat_message('user'):
        st.text(user_input)

    CONFIG = {"configurable": {"thread_id": st.session_state['thread_id']}}

    with st.chat_message('assistant'):
        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in workflow.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages"
            )
        )

    st.session_state['message_history'].append({'role':'assistant', 'content':ai_message})