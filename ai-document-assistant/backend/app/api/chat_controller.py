from fastapi import FastAPI, APIRouter, File, UploadFile, Request, WebSocket, status, BackgroundTasks
from fastapi.responses import HTMLResponse, RedirectResponse
from dotenv import load_dotenv
from app.services.chat_service import upload_file_service, websocket_chat_service

router = APIRouter()

@router.get("/home")
async def get_chat():
    return {"text": "hello"}

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    await upload_file_service(file)
    return {"filename": file.filename}

@router.websocket("/send")
async def websocket_chat(websocket: WebSocket):
    await websocket_chat_service(websocket)