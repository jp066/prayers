from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apps.prayers.core.config import settings
from apps.prayers.api import prayers_router, examination_router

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
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro dos roteadores de endpoint
app.include_router(prayers_router.router)
app.include_router(examination_router.router)

@app.get("/health", tags=["Infraestrutura"], summary="Verificar integridade da API")
def health_check():
    """
    Retorna o status atual de funcionamento da API para checagem de integridade (health check).
    """
    return {
        "status": "healthy",
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
