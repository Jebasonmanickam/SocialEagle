
import os
import tempfile
import streamlit as st

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS


# --------------------------------
# 1. Configuration
# --------------------------------

load_dotenv()

st.set_page_config(
    page_title="Multi-PDF RAG",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Multi-PDF RAG Application")
st.write("Upload multiple PDFs and ask questions across all documents.")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("OPENAI_API_KEY not found. Check your .env file.")
    st.stop()


# --------------------------------
# 2. Initialize Models
# --------------------------------

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=api_key
)


# --------------------------------
# 3. Session State
# --------------------------------

if "store" not in st.session_state:
    st.session_state.store = None

if "indexed_files" not in st.session_state:
    st.session_state.indexed_files = []

if "chunk_count" not in st.session_state:
    st.session_state.chunk_count = 0


# --------------------------------
# 4. PDF Upload
# --------------------------------

uploaded_files = st.file_uploader(
    "Upload multiple PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# --------------------------------
# 5. Process and Index PDFs
# --------------------------------

if st.button("Build Knowledge Base"):

    if not uploaded_files:
        st.warning("Please upload at least one PDF.")

    else:

        all_chunks = []

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        progress = st.progress(0)

        for index, uploaded_file in enumerate(uploaded_files):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_path = temp_file.name

            try:
                loader = PyPDFLoader(temp_path)

                documents = loader.load()

                # Preserve original filename and page number
                for document in documents:
                    document.metadata["source"] = uploaded_file.name

                chunks = splitter.split_documents(documents)

                all_chunks.extend(chunks)

            finally:
                os.remove(temp_path)

            progress.progress(
                (index + 1) / len(uploaded_files)
            )

        if all_chunks:

            with st.spinner("Creating embeddings and FAISS database..."):

                store = FAISS.from_documents(
                    all_chunks,
                    embeddings
                )

                st.session_state.store = store

                st.session_state.chunk_count = len(all_chunks)

                st.session_state.indexed_files = [
                    f.name for f in uploaded_files
                ]

            st.success(
                f"Successfully indexed {len(all_chunks)} chunks!"
            )


# --------------------------------
# 6. Display Index Information
# --------------------------------

if st.session_state.store is not None:

    st.divider()

    st.subheader("Knowledge Base Information")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Chunks",
            st.session_state.chunk_count
        )

    with col2:
        st.metric(
            "Total PDFs",
            len(st.session_state.indexed_files)
        )

    st.write("**Uploaded Documents:**")

    for filename in st.session_state.indexed_files:
        st.write(f"📄 {filename}")


# --------------------------------
# 7. Question Answering
# --------------------------------

st.divider()

st.subheader("Ask Your Documents")

question = st.text_input(
    "Enter your question",
    placeholder="Example: How many leave days do new joiners get?"
)

if st.button("Get Answer"):

    if st.session_state.store is None:

        st.warning("Please build the knowledge base first.")

    elif not question.strip():

        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching documents and generating answer..."):

            # Retrieve relevant chunks from ALL PDFs
            retriever = st.session_state.store.as_retriever(
                search_kwargs={"k": 8}
            )

            retrieved_docs = retriever.invoke(question)

            # Remove duplicate source pages
            source_pages = set()

            context_parts = []

            for doc in retrieved_docs:

                filename = doc.metadata.get("source", "Unknown")
                page = doc.metadata.get("page", "Unknown")

                source_pages.add((filename, page))

                context_parts.append(
                    f"""
                    Source: {filename}
                    Page: {page + 1 if isinstance(page, int) else page}

                    Content:
                    {doc.page_content}
                    """
                )

            context = "\n\n".join(context_parts)

            # Generate answer using retrieved context
            prompt = f"""
            You are a document question-answering assistant.

            Answer the user's question using ONLY the provided context.

            Instructions:
            1. Do not invent information.
            2. If information is unavailable, clearly say so.
            3. Compare information from different documents.
            4. If documents contain conflicting information,
               explicitly identify the disagreement.
            5. Mention which document supports each relevant claim.
            6. Do not silently choose one conflicting answer.

            Context:
            {context}

            User Question:
            {question}

            Provide a clear and concise answer.
            """

            response = llm.invoke(prompt)

        # --------------------------------
        # 8. Display Answer
        # --------------------------------

        st.subheader("Answer")

        st.write(response.content)

        # --------------------------------
        # 9. Display Sources
        # --------------------------------

        st.subheader("Sources")

        for filename, page in sorted(source_pages):

            display_page = (
                page + 1 if isinstance(page, int) else page
            )

            st.caption(
                f"📄 {filename} — Page {display_page}"
            )

        st.success(
            f"Retrieved {len(retrieved_docs)} relevant chunks "
            f"from {len(source_pages)} source pages."
        )


# --------------------------------
# 10. Clear Knowledge Base
# --------------------------------

if st.button("Clear Knowledge Base"):

    st.session_state.store = None
    st.session_state.indexed_files = []
    st.session_state.chunk_count = 0

    st.rerun()
