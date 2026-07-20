from fastapi import FastAPI

from app.memory import create_database

from app.api.upload import router as upload_router
from app.api.search import router as search_router
from app.api.ask import router as ask_router
from app.api.memory_api import router as memory_router


app = FastAPI(

    title="Enterprise Knowledge Agent",

    version="1.0"

)


# -----------------------------
# Initialize Database
# -----------------------------

create_database()


# -----------------------------
# Register API Routes
# -----------------------------

app.include_router(upload_router)

app.include_router(search_router)

app.include_router(ask_router)

app.include_router(memory_router)


# -----------------------------
# Home Endpoint
# -----------------------------

@app.get("/")
def home():

    return {

        "message": "Enterprise Knowledge Agent API is running."

    }