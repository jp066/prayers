from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from api import prayers_router, examination_router, bible_router
 
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=(
        "API REST para disponibilização das principais orações da Igreja Católica "
        "e Exame de Consciência estruturado. Fonte de dados para a plataforma Ordinarium."
    ),
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuração do Middleware de CORS para permitir requisições cross-origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

api = APIRouter(prefix="/api/v1")

api.include_router(prayers_router.router)
api.include_router(examination_router.router)
api.include_router(bible_router.router)

@api.get("/health", tags=["Infraestrutura"], summary="Verificar integridade da API")
def health_check():
    """
    Retorna o status atual de funcionamento da API para checagem de integridade (health check).
    """
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION
    }

app.include_router(api)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
