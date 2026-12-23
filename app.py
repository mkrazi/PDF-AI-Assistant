
import streamlit as st
import tempfile
import os

from dotenv import load_dotenv


from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings


# Load API key
# Load API key
load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["OPENROUTER_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.error("OpenRouter API key is missing.")
    st.stop()

# Configure OpenRouter
llm = ChatOpenAI(
    model="openrouter/free",
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    temperature=0,
    max_retries=2
)


# Create vector database from uploaded PDF
@st.cache_resource
def create_vector_store(pdf_bytes):

    # Save uploaded PDF temporarily
    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_file.write(pdf_bytes)
        pdf_path = temp_file.name

    try:
        # Load PDF
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        # Split PDF into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = text_splitter.split_documents(documents)

        # Create embeddings
        embeddings = HuggingFaceEmbeddings(
             model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Create FAISS database
        vector_store = FAISS.from_documents(
            chunks,
            embeddings
        )

        return vector_store

    finally:
        os.remove(pdf_path)


# Prompt template
prompt = PromptTemplate.from_template(
    """
    Answer the question using only the following context.
    And give examples whenever possible.

    If the answer is not available in the context,
    say that you cannot find the answer in the PDF.

    Context:
    {context}

    Question:
    {question}
    """
)


# Streamlit frontend
st.set_page_config(
    page_title="PDF AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 PDF AI Assistant")

st.write(
    "Upload a PDF and ask questions about its content."
)


# Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    st.write("File name:", uploaded_file.name)

    try:
        with st.spinner("Processing PDF..."):

            vector_store = create_vector_store(
                uploaded_file.getvalue()
            )

        st.success("PDF processed successfully!")

        # Question input
        question = st.text_input(
            "Ask a question about your PDF"
        )

        # Ask AI button
        if st.button("Ask AI"):

            if question.strip() == "":
                st.warning("Please enter a question.")

            else:
                with st.spinner("AI is thinking..."):

                    results = vector_store.similarity_search(
                        question,
                        k=3
                    )

                    context = "\n\n".join(
                        document.page_content
                        for document in results
                    )

                    final_prompt = prompt.format(
                        context=context,
                        question=question
                    )

                    try:
                        response = llm.invoke(final_prompt)

                        st.subheader("AI Answer")

                        if isinstance(response.content, str):
                            st.markdown(response.content)

                        else:
                            answer = ""

                            for item in response.content:
                                if item.get("type") == "text":
                                    answer += item["text"]

                            st.markdown(answer)

                    except Exception as e:
                        st.error(f"OpenRouter API Error: {e}")

    except Exception as e:
        st.error(f"PDF Processing Error: {e}")
