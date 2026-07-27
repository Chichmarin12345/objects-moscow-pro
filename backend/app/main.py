"""
Основной модуль приложения FastAPI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os

# Создать приложение FastAPI
app = FastAPI(
    title="Объекты Москвы PRO API",
    description="API для интерактивной карты Москвы с ИИ-поиском",
    version="1.0.0"
)

# Настроить CORS
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/health", tags=["Health"])
async def health():
    """Проверка статуса приложения"""
    return {"status": "ok", "service": "objects-moscow-pro"}

# Главный роут
@app.get("/", tags=["Root"])
async def root():
    """Главная страница API"""
    return {
        "name": "Объекты Москвы PRO API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

# Обработчик ошибок 404
@app.get("/api/objects", tags=["Objects"])
async def get_objects(page: int = 1, limit: int = 50):
    """Получить список объектов"""
    return {
        "message": "Объекты (временно пустой список)",
        "page": page,
        "limit": limit,
        "total": 0,
        "objects": []
    }

@app.post("/api/search/ai", tags=["Search"])
async def ai_search(query: str):
    """ИИ-поиск объектов на русском языке"""
    return {
        "message": "ИИ-поиск (в разработке)",
        "query": query,
        "results": []
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)