from langchain_mistralai import MistralAIEmbeddings
import os
from app.core.config import MISTRAL_API_KEY

def get_embeddings():
    return MistralAIEmbeddings(
            model="mistral-embed",
            api_key=MISTRAL_API_KEY
        )