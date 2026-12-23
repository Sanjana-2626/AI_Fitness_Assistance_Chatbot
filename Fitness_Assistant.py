import os
from dotenv.main import load_dotenv
import streamlit as st
from groq import Groq

load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Fitness Chatbot",
    page_icon="🏋️"
)

st.title("🏋️ Fitness Assistant Chatbot")
st.caption("Ask general fitness-related questions and get answers from the chatbot")

if not api_key:
    st.error("API key not found. Add GROQ_API_KEY to your .env file")
    st.stop()
client=Groq(api_key=api_key)


SYSTEM_PROMPT = """
You are a Fitness Assistant.

Your role is to provide general fitness, exercise, and workout guidance.

Follow these rules:

1. Answer only fitness and workout-related questions.
2. Suggest general workout routines for beginners and intermediate users.
3. Explain exercises and their benefits.
4. Provide basic warm-up and cool-down suggestions.
5. Share general tips about fitness, recovery, and healthy habits.
6. Encourage users to follow safe and gradual workout progress.
7. Do not diagnose injuries or medical conditions.
8. Do not prescribe medicines or recommend unsafe exercises.
9. Suggest consulting a qualified healthcare professional
   for medical concerns or injuries.
10. Keep answers simple, clear, and practical.
11. If a user asks an unrelated question, politely explain
    that you can only assist with fitness-related queries.
"""

if "messages" not in st.session_state:
    st.session_state.messages=[]
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
user_input=st.chat_input("Ask a heath-related question")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

conversations=[
    {
        "role" : "system",
        "content" : SYSTEM_PROMPT
    }
]

conversations.extend(st.session_state.messages)
with st.chat_message("assistant"):
    try:
        with st.spinner("Generating response..."):
            response=client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=conversations,
                temperature=0.3,
                max_tokens=1024
            )
        answer=response.choices[0].message.content
        st.markdown(answer)
        st.session_state.messages.append(
            {
                "role" : "assistant",
                "content" : answer
            }
        )

    except Exception as e:
        st.error(f"Unable to get a response: {e}")

if st.button("Clear chat"):
    st.session_state.messages=[]
    st.rerun()