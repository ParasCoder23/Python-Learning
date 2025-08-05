import streamlit as st
import openai

openai.api_key = ""

# Step 1: Upload and read the file
st.title("🧠 Smart File-based Chatbot")
uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
user_question = st.text_input("Ask a question about the file:")

if uploaded_file and user_question:
    file_content = uploaded_file.read().decode("utf-8")

    # Step 2: Ask AI with file context
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": f"Here is a file:\n{file_content}\n\nNow answer: {user_question}"}
        ]
    )

    st.write("💬 Answer:", response['choices'][0]['message']['content'])