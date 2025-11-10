"""
Simple langchain Streamlit App with Groq
A beginner friendly version focussing on core concepts 

"""

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
import os

## page config
st.set_page_config(page_title="Simple Langchain Chatbot with Groq", page_icon="🚀")

# Title
st.title("🚀 Simple Langchain Chat with Groq")
st.markdown("Learn Langchain basics with Groq's utlra-fast interference!")

with st.sidebar:
    st.header("Settings")

    ## Api Key
    api_key=st.text_input("GROQ API KEY", type="password", help="Get Free API Key at console.groq.com")

    ## Model Selection
    model_name = st.selectbox(
        "Model",
        ["llama-3.1-8b-instant", "openai/gpt-oss-120b"],
        index=0

    )

    # clear button 
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Initialize the chat history
if "messages" not in st.session_state: 
    st.session_state.messages = []

## Initialize LLM 
@st.cache_resource
def get_chain(api_key, model_name):
    if not api_key:
        return None
    
    ## Initialize the Groq Model
    llm = ChatGroq(groq_api_key=api_key,
             model_name=model_name,
             temperature=0.7,
             streaming=True)
    
    # Create prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are helpful assistant powered by Groq. Answer questions clearly and concisely."), 
        ("user", "{question}")
    ])

    # create a chain 
    chain = prompt | llm | StrOutputParser()

    return chain


chain = get_chain(api_key, model_name)

if not chain: 
    st.warning("Please enter your groq API key in the sidebar to start chatting!")
    st.markdown("[Get your free API key here](https;//console.groq.com)")
else:
    ## display the chat message
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    ## chat input
    if question:= st.chat_input("Ask me anything"):
        ## Add user message to session state
        st.session_state.messages.append({"role": "user", "content":question})
        # writing user message
        with st.chat_message("user"):
            st.write(question)

        # generate response 
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try: 
                # streaming response from groq
                for chunk in chain.stream({"question": question}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + " ")
                message_placeholder.markdown(full_response)

                # Add to history
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Error: {str(e)}")

## Examples 
st.markdown("---")
st.markdown("### 💡 Try these examples:")
col1, col2 = st.columns(2)
with col1:
    st.markdown("- What is langchain?")
    st.markdown("- Explain groq LPU technology")
with col2:
    st.markdown("- How do I learn programming?")
    st.markdown("- Write a haiku about AI")

## Footer
st.markdown("---")
st.markdown("Built with langchain & Groq | Experience the speed! ⚡")

