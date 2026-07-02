from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from models.schemas import BibleBookInfo, BibleChapter, BibleVerse, BibleSearchResult
from services.bible_service import bible_service

router = APIRouter(prefix="/bible", tags=["Bíblia Sagrada"])

@router.get("/books", response_model=List[BibleBookInfo], summary="Listar todos os livros da Bíblia")
def list_books():
    """
    Retorna a lista completa dos 73 livros da Bíblia Sagrada Católica (incluindo deuterocanônicos),
    contendo nome, abreviação, quantidade de capítulos e indicação do testamento (Antigo/Novo).
    """
    return bible_service.list_books()

@router.get("/books/{book_abbrev_or_name}", response_model=BibleBookInfo, summary="Obter detalhes de um livro")
def get_book_info(book_abbrev_or_name: str):
    """
    Retorna informações resumidas sobre um livro específico da Bíblia, identificado por seu nome ou abreviação.
    """
    info = bible_service.get_book_info(book_abbrev_or_name)
    if not info:
        raise HTTPException(
            status_code=404, 
            detail=f"Livro '{book_abbrev_or_name}' não encontrado na base de dados."
        )
    return info

@router.get("/search", response_model=List[BibleSearchResult], summary="Pesquisar termo na Bíblia")
def search_bible(
    q: str = Query(..., description="Termo a ser pesquisado (mínimo de 3 caracteres)"),
    limit: int = Query(50, description="Limite máximo de resultados retornados")
):
    """
    Realiza uma busca textual e retorna as ocorrências que contêm o termo pesquisado,
    identificando o livro, a abreviação, o capítulo, o versículo e o texto.
    """
    if len(q.strip()) < 3:
        raise HTTPException(
            status_code=400, 
            detail="O termo de busca deve conter pelo menos 3 caracteres."
        )
    return bible_service.search_text(query=q, limit=limit)

@router.get("/{book}/{chapter}", response_model=BibleChapter, summary="Obter capítulo completo")
def get_chapter(book: str, chapter: int):
    """
    Retorna todos os versículos de um capítulo de um livro específico, identificado pelo nome ou abreviação.
    """
    chapter_data = bible_service.get_chapter(book, chapter)
    if not chapter_data:
        raise HTTPException(
            status_code=404, 
            detail=f"Capítulo {chapter} do livro '{book}' não encontrado."
        )
    return chapter_data

@router.get("/{book}/{chapter}/{verse}", response_model=BibleVerse, summary="Obter versículo específico")
def get_verse(book: str, chapter: int, verse: int):
    """
    Retorna o texto de um versículo específico de um capítulo e livro selecionados.
    """
    verse_data = bible_service.get_verse(book, chapter, verse)
    if not verse_data:
        raise HTTPException(
            status_code=404, 
            detail=f"Versículo {verse} do capítulo {chapter} no livro '{book}' não encontrado."
        )
    return verse_data
