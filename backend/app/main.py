from fastapi import FastAPI

from app.api.health import router as health_router
from app.config.settings import settings
from app.api.chat import router as chat_router



app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
)

app.include_router(health_router)

app.include_router(chat_router)


@app.get("/")
def root():

    return {    
    
    "message": "AryaAI is running 🚀"
}
    