import os
from langchain_mistralai import ChatMistralAI

def get_llm():

    return ChatMistralAI(
        model="mistral-small-latest",
        api_key=os.getenv("MISTRAL_API_KEY")
    )