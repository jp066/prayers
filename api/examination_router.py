from fastapi import APIRouter, HTTPException
from typing import List
from apps.prayers.models.schemas import ExaminationCategory
from apps.prayers.services.data_service import data_service

router = APIRouter(prefix="/examination", tags=["Exame de Consciência"])

@router.get("", response_model=List[ExaminationCategory], summary="Obter o exame de consciência completo")
def get_full_examination():
    """
    Retorna o exame de consciência completo organizado por categorias e suas respectivas perguntas reflexivas.
    """
    return data_service.get_examination()

@router.get("/categories", response_model=List[str], summary="Listar apenas as categorias")
def get_categories():
    """
    Retorna apenas a lista contendo os nomes de todas as categorias do exame de consciência.
    """
    return data_service.get_examination_categories()

@router.get("/{category}", response_model=ExaminationCategory, summary="Obter perguntas por categoria")
def get_examination_by_category(category: str):
    """
    Retorna as perguntas reflexivas correspondentes a uma categoria específica do exame de consciência.
    """
    result = data_service.get_examination_by_category(category_name=category)
    if not result:
        raise HTTPException(
            status_code=404, 
            detail=f"Categoria de exame de consciência '{category}' não encontrada."
        )
    return result
