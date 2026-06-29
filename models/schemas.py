from pydantic import BaseModel, Field
from typing import List

class Prayer(BaseModel):
    id: int = Field(..., description="ID identificador único da oração")
    slug: str = Field(..., description="Slug URL-friendly para a rota da oração")
    title: str = Field(..., description="Título da oração")
    category: str = Field(..., description="Categoria temática da oração")
    text: str = Field(..., description="Texto completo da oração")
    source: str = Field(..., description="Origem, autor ou fonte da oração")
    language: str = Field("pt-BR", description="Idioma da oração (padrão: pt-BR)")

class ExaminationCategory(BaseModel):
    category: str = Field(..., description="Nome da categoria do exame de consciência")
    questions: List[str] = Field(..., description="Lista de perguntas reflexivas para a categoria")
