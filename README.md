# AI Chatbot with Memory

Complete starter project for a FastAPI + LangChain + OpenAI chatbot with SQLite conversation history, long-term memory, and conversation summaries.

## 1. Add your API key

Open the `.env` file in the project root and replace `paste-your-key-here` with your own OpenAI API key. Do not share the key or commit `.env` to Git.

## 2. Open the project in VS Code

Open the extracted `AI_Chatbot_Memory` folder. Open a PowerShell terminal in that folder.

## 3. Create and activate a virtual environment (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal only, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 4. Install packages

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 5. Initialize SQLite

```powershell
python -m backend.database
```

This creates `data/chatbot.db` and the required tables. Existing database data is not deleted.

## 6. Start the FastAPI backend

In terminal 1:

```powershell
python -m uvicorn backend.main:app --reload
```

Open API documentation: http://127.0.0.1:8000/docs

## 7. Start the Streamlit frontend

In terminal 2, from the same project folder and with the venv activated:

```powershell
python -m streamlit run frontend/app.py
```

## Features

- Chat endpoint: `POST /chat`
- Save/view/delete memories
- Per-session conversation history
- List and delete sessions
- Generate and retrieve conversation summaries
- SQLite database stored under `data/chatbot.db`

## Important

- Run commands from the project root (`AI_Chatbot_Memory`).
- Python code belongs in `.py` files, not directly in PowerShell.
- Keep your API key private.
- The automatic memory extractor stores only explicit, suitable facts; review saved memories through the API.
