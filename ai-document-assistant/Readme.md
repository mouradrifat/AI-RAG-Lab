# AI-document-assistant

This project is purposed to create RAG(retriever-augmented-generation) chatbot application using fastapi and docker.

If you upload `.pdf` file, RAG chatbot performs Q&A based on your document.

## Table of Content

- Getting Started
- Usage
  - Starting the local server
  - Deploying the server

## Getting Started

3. Install Python packages in your virtual environment.

   ```
   pip install -r requirements.txt
   ```
4. Set `OPEN_AI_API_KEY` on `.env` file in the `app` directory.

   ```
   # app/.env
   OPENAI_API_KEY =
   ```

# Usage

## Starting the local server

```powershell
cd app
uvicorn main:app --reload
```

## Deploying the server

1. Set `OPEN_AI_API_KEY` on `Dockerfile`.

   ```Docker
   FROM python:3.10

   WORKDIR /code

   COPY . /code

   RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

   ENV OPENAI_API_KEY "ENTER YOUR OPENAI API KEY"

   WORKDIR /code/app

   CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   ```
2. Build docker-image.

   ```powershell
   docker build --pull --rm -f "Dockerfile" -t langchainappwithfastapi:latest "." 
   ```
3. Create docker-container.

   ```powershell
   docker run -d --name container -p 8000:8000 langchainappwithfastapi
   ```
