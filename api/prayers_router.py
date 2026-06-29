from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from apps.prayers.models.schemas import Prayer
from apps.prayers.services.data_service import data_service

router = APIRouter(prefix="/prayers", tags=["Orações"])

@router.get("", response_model=List[Prayer], summary="Listar todas as orações")
def list_prayers(category: Optional[str] = Query(None, description="Filtrar orações por categoria")):
    """
    Retorna a lista completa de orações cadastradas, com suporte a filtro por categoria.
    """
    return data_service.get_prayers(category=category)

@router.get("/search", response_model=List[Prayer], summary="Buscar orações por termo")
def search_prayers(q: str = Query(..., description="Termo de busca (no título, texto ou categoria)")):
    """
    Pesquisa orações que correspondam ao termo informado, de maneira case-insensitive e desconsiderando acentos.
    """
    return data_service.search_prayers(query=q)

@router.get("/random", response_model=Prayer, summary="Obter uma oração aleatória")
def get_random_prayer():
    """
    Retorna uma oração selecionada de forma aleatória do banco de dados em memória.
    """
    prayer = data_service.get_random_prayer()
    if not prayer:
        raise HTTPException(status_code=404, detail="Nenhuma oração cadastrada na base de dados.")
    return prayer

@router.get("/{slug}", response_model=Prayer, summary="Obter oração pelo slug")
def get_prayer(slug: str):
    """
    Retorna os detalhes completos de uma oração identificada por seu slug único.
    """
    prayer = data_service.get_prayer_by_slug(slug=slug)
    if not prayer:
        raise HTTPException(status_code=404, detail=f"Oração com o slug '{slug}' não encontrada.")
    return prayer
