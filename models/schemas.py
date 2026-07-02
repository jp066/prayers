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

class ExaminationQuestion(BaseModel):
    text: str = Field(..., description="Texto da pergunta reflexiva")
    response: bool = Field(..., description="Resposta indicadora de pecado (true para Sim, false para Não)")

class ExaminationCategory(BaseModel):
    category: str = Field(..., description="Nome da categoria do exame de consciência")
    questions: List[ExaminationQuestion] = Field(..., description="Lista de perguntas reflexivas estruturadas com respostas")

class BibleVerse(BaseModel):
    number: int = Field(..., description="Número do versículo")
    text: str = Field(..., description="Texto do versículo")

class BibleChapter(BaseModel):
    chapter: int = Field(..., description="Número do capítulo")
    verses: List[BibleVerse] = Field(..., description="Lista de versículos do capítulo")

class BibleBookInfo(BaseModel):
    name: str = Field(..., description="Nome do livro (ex: Gênesis)")
    abbrev: str = Field(..., description="Abreviação do livro (ex: gn)")
    chapters_count: int = Field(..., description="Quantidade total de capítulos no livro")
    testament: str = Field(..., description="Testamento ao qual pertence o livro ('Antigo' ou 'Novo')")

class BibleSearchResult(BaseModel):
    book: str = Field(..., description="Nome do livro onde foi encontrado o termo")
    abbrev: str = Field(..., description="Abreviação do livro")
    chapter: int = Field(..., description="Número do capítulo")
    verse: int = Field(..., description="Número do versículo")
    text: str = Field(..., description="Texto do versículo correspondente")

