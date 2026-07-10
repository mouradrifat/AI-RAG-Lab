import os
from fastapi import UploadFile, WebSocket
from httpx import get
from langchain_pinecone import PineconeVectorStore
from app.utils.utils import load_split_pdf_file
from app.core.embeddings import get_embeddings
from langchain_core.messages import HumanMessage
from pinecone import Pinecone, ServerlessSpec
from app.core.config import PINECONE_API_KEY, PINECONE_INDEX_NAME
from app.core.llm import get_llm



BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(BASE_DIR, "documents")
embeddings = get_embeddings()
llm = get_llm()


async def upload_file_service(file: UploadFile):
    if file.filename.endswith('.pdf'):

        file_path = os.path.join(DOCS_DIR, file.filename)
        contents = await file.read()
        with open(file_path, "wb") as f:
            f.write(contents)

    create_db_from_file(file)


def create_db_from_file(uploaded_file):
    pc = Pinecone(api_key=PINECONE_API_KEY)

    if not pc.has_index(PINECONE_INDEX_NAME):
        pc.create_index(
        name=PINECONE_INDEX_NAME,
        dimension=1024,  # mistral
        metric="cosine",
        spec=ServerlessSpec(cloud="aws", region="us-east-1")
    )
    file_path = os.path.join(DOCS_DIR, uploaded_file.filename)
    documents = load_split_pdf_file(file_path)
    PineconeVectorStore.from_documents(
        documents=documents,
        index_name=PINECONE_INDEX_NAME,
        embedding=embeddings
    )
    

async def websocket_chat_service(websocket: WebSocket):
    await websocket.accept()
    while True:
        user_input = await websocket.receive_text()
           
        vectorstore = PineconeVectorStore.from_existing_index(
            index_name=PINECONE_INDEX_NAME,
            embedding=get_embeddings()
        )

        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
        docs = retriever.invoke(user_input)

        context = "\n\n".join([doc.page_content for doc in docs])

        prompt = f"""
        You are an AI assistant.

        Use the context below to answer the question.
        If the context is not enough, you can use your general knowledge.

        Context:
        {context}

        Question:
        {user_input}
        """

        response = llm.invoke(prompt)

        await websocket.send_text(response.content)
