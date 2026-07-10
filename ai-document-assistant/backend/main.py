
from fastapi import FastAPI
from app.api.chat_controller import router as chat_router
from app.core.cors import setup_cors


app = FastAPI()
setup_cors(app)

app.include_router(chat_router)
