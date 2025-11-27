from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.utils.router import router as code_router
from src.utils.router import start_chat
from src.vacancy.routers import router as vacancy_router

app = FastAPI(title="Core API")
router = APIRouter()


@router.get("/", tags=["healthcheck"])
async def health_check() -> JSONResponse:
    """Проверка работоспособности сервиса"""
    return JSONResponse(content={"status": "OK"}, status_code=200)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # фронтенд
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)
app.include_router(vacancy_router)
app.include_router(code_router)
