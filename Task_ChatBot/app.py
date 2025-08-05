# import streamlit as st
# from PyPDF2 import PdfReader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain_community.embeddings import OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain.chains.question_answering import load_qa_chain
# from langchain_community.chat_models import ChatOpenAI
 
 
# OPENAI_API_KEY = "" #Pass your key here
 
# #Upload PDF files
# st.header("My first Chatbot")
 
# with  st.sidebar:
#     st.title("Your Documents")
#     file = st.file_uploader(" Upload a PDf file and start asking questions", type="pdf")
 
# #Extract the text
# if file is not None:
#     pdf_reader = PdfReader(file)
#     text = ""
#     for page in pdf_reader.pages:
#         text += page.extract_text()
#         #st.write(text)
 
# #Break it into chunks
#     text_splitter = RecursiveCharacterTextSplitter(
#         separators="\n",
#         chunk_size=1000,
#         chunk_overlap=150,
#         length_function=len
#     )
#     chunks = text_splitter.split_text(text)
#     #st.write(chunks)
 
#     # generating embedding
#     embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
 
 
#     # creating vector store - FAISS
#     vector_store = FAISS.from_texts(chunks, embeddings)
 
 
#     # get user question
#     user_question = st.text_input("Type Your question here")
 
 
#     # do similarity search
#     if user_question:
#         match = vector_store.similarity_search(user_question)
#         #st.write(match)
 
 
#         #define the LLM
#         llm = ChatOpenAI(
#             openai_api_key = OPENAI_API_KEY,
#             temperature = 0,
#             max_tokens = 1000,
#             model_name = "gpt-3.5-turbo"
#         )
 
 
#         #output results
#         #chain -> take the question, get relevant document, pass it to the LLM, generate the output
#         chain = load_qa_chain(llm, chain_type="stuff")
#         response = chain.run(input_documents = match, question = user_question)
#         st.write(response)



import streamlit as st
import os
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain_community.chat_models import ChatOpenAI
from dotenv import load_dotenv

# load_dotenv()
OPENAI_API_KEY = ""

# 🧠 Title
st.header("💬 Ask Your PDF | Powered by GPT-4")

# 📄 Upload PDF
with st.sidebar:
    st.title("📁 Document Zone")
    file = st.file_uploader("Upload your PDF file", type="pdf")

# 📘 Extract and process text
if file is not None:
    pdf_reader = PdfReader(file)
    text = ""

    # Limit page reads for speed
    for page in pdf_reader.pages[:5]:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    # 🔍 Text splitting
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n"],
        chunk_size=700,
        chunk_overlap=100,
        length_function=len
    )

    if 'chunks' not in st.session_state:
        st.session_state.chunks = text_splitter.split_text(text)

    # ⚙️ Embeddings using HuggingFace (no API calls needed)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 🧠 Vector search with FAISS
    vector_store = FAISS.from_texts(st.session_state.chunks, embeddings)

    # 🗣️ User Question Input
    user_question = st.text_input("Ask a question about your document")

    if user_question:
        with st.spinner("⚡ GPT-4 thinking fast..."):
            match = vector_store.similarity_search(user_question)

            # 🚀 GPT-4 Model Setup
            llm = ChatOpenAI(
                model_name="gpt-4",
                temperature=0,
                max_tokens=1000,
                openai_api_key=OPENAI_API_KEY  # ← uses your key directly
            )

            # 🔄 QA Chain
            chain = load_qa_chain(llm, chain_type="stuff")
            response = chain.invoke({"input_documents": match, "question": user_question})

            # ✅ Show result
            st.success("Here's what GPT-4 found:")
            st.write(response)
