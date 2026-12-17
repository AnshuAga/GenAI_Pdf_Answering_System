import streamlit as st
from PyPDF2 import PdfReader

from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.prompts import ChatPromptTemplate

# OpenAI API Key
OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"


# Streamlit UI
st.header("NoteBot")

with st.sidebar:
    st.title("My Notes")
    file = st.file_uploader(
        "Upload notes PDF and start asking questions",
        type="pdf"
    )

# Process PDF only if uploaded
if file is not None:

    # Extract text from PDF
    my_pdf = PdfReader(file)
    text = ""

    for page in my_pdf.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    # Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        length_function=len
    )

    chunks = splitter.split_text(text)

    # Create embeddings
    embeddings = OpenAIEmbeddings(
        api_key=OPENAI_API_KEY
    )

    # Store embeddings in FAISS
    vector_store = FAISS.from_texts(
        chunks,
        embeddings
    )

    # User query
    user_query = st.text_input("Type your query here")

    if user_query:

        # Semantic search
        matching_chunks = vector_store.similarity_search(user_query)

        # LLM
        llm = ChatOpenAI(
            api_key=OPENAI_API_KEY,
            model="gpt-3.5-turbo",
            temperature=0,
            max_tokens=300
        )

        # Prompt
        customized_prompt = ChatPromptTemplate.from_template(
            """
You are my assistant tutor.

Answer the question based on the following context.

If the answer is not available in the context, simply say:
"I don't know Jenny."

Context:
{context}

Question:
{input}
"""
        )

        # Create chain
        chain = create_stuff_documents_chain(
            llm,
            customized_prompt
        )

        # Generate response
        output = chain.invoke(
            {
                "context": matching_chunks,
                "input": user_query
            }
        )

        st.write(output)