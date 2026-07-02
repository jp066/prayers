import json
import unicodedata
from typing import List, Optional, Dict
from core.config import settings
from models.schemas import BibleBookInfo, BibleChapter, BibleVerse, BibleSearchResult

# Mapeamento de abreviações para os nomes clássicos presentes no arquivo JSON da tradução do Pe. Matos Soares
BIBLE_MAP = {
    "gn": ("Gênesis", "Antigo"),
    "ex": ("Êxodo", "Antigo"),
    "lv": ("Levítico", "Antigo"),
    "nm": ("Números", "Antigo"),
    "dt": ("Deuteronómio", "Antigo"),
    "js": ("Livro de Josué", "Antigo"),
    "jz": ("Livro dos Juízes", "Antigo"),
    "rt": ("Livro de Rute", "Antigo"),
    "1sm": ("Livro Primeiro de Samuel", "Antigo"),
    "2sm": ("Livro Segundo de Samuel", "Antigo"),
    "1rs": ("Livro Primeiro dos Reis", "Antigo"),
    "2rs": ("Livro Segundo dos Reis", "Antigo"),
    "1cr": ("Livro Primeiro das Crónicas", "Antigo"),
    "2cr": ("Livro Segundo das Crónicas", "Antigo"),
    "esd": ("Livro de Esdras", "Antigo"),
    "ne": ("Livro de Neemias", "Antigo"),
    "tb": ("Livro de Tobias", "Antigo"),
    "jdt": ("Livro de Judit", "Antigo"),
    "est": ("Livro de Ester", "Antigo"),
    "1mc": ("Livro Primeiro dos Macabeus", "Antigo"),
    "2mc": ("Livro Segundo dos Macabeus", "Antigo"),
    "jo": ("Livro de Job (Jó)", "Antigo"),
    "sl": ("Salmos", "Antigo"),
    "pv": ("Livro dos Provérbios", "Antigo"),
    "ec": ("Livro do Eclesiaste", "Antigo"),
    "ct": ("Cânticos dos Cânticos", "Antigo"),
    "sb": ("Livro da Sabedoria", "Antigo"),
    "eclo": ("Eclesiástico", "Antigo"),
    "is": ("Profecia de Isaías", "Antigo"),
    "jr": ("Profecia de Jeremias", "Antigo"),
    "lm": ("Trenos ou Lamentações de Jeremias", "Antigo"),
    "bar": ("Profecia de Baruch", "Antigo"),
    "ez": ("Profecia de Ezequiel", "Antigo"),
    "dn": ("Profecia de Daniel", "Antigo"),
    "os": ("Oseias", "Antigo"),
    "jl": ("Profecia de Joel", "Antigo"),
    "am": ("Profecia de Amós", "Antigo"),
    "ob": ("Profecia de Abdias", "Antigo"),
    "jon": ("Profecia de Jonas", "Antigo"),
    "mq": ("Profecia de Miqueias", "Antigo"),
    "na": ("Profecia de Naum", "Antigo"),
    "hc": ("Profecia de Habucuc", "Antigo"),
    "sf": ("Profecia de Sofonias", "Antigo"),
    "ag": ("Profecia de Ageu", "Antigo"),
    "zc": ("Profecia de Zacarias", "Antigo"),
    "ml": ("Profecia de Malaquias", "Antigo"),
    "mt": ("Evangelho segundo S. Mateus", "Novo"),
    "mc": ("Evangelho segundo S. Marcos", "Novo"),
    "lc": ("Evangelho segundo S. Lucas", "Novo"),
    "joao": ("Evangelho segundo S. João", "Novo"),
    "at": ("Atos dos Apóstolos", "Novo"),
    "rm": ("Epístola aos Romanos", "Novo"),
    "1co": ("Primeira Epístola aos Coríntios", "Novo"),
    "2co": ("Segunda Epístola aos Coríntios", "Novo"),
    "gl": ("Epístola aos Galatas", "Novo"),
    "ef": ("Epístola aos Efésios", "Novo"),
    "fp": ("Epístola aos Filipenses", "Novo"),
    "cl": ("Epístola aos Colossenses", "Novo"),
    "1ts": ("Primeira Epístola aos Tessalonicenses", "Novo"),
    "2ts": ("Segunda Epístola aos Tessalonicenses", "Novo"),
    "1tm": ("Primeira Epístola a Timóteo", "Novo"),
    "2tm": ("Segunda Epístola a Timóteo", "Novo"),
    "tt": ("Epístola a Títo", "Novo"),
    "fm": ("Epístola a Filémon", "Novo"),
    "hb": ("Epístola aos Hebreus", "Novo"),
    "tg": ("Epístola de S. Tiago", "Novo"),
    "1pe": ("Primeira Epístola de S. Pedro", "Novo"),
    "2pe": ("Segunda Epístola de S. Pedro", "Novo"),
    "1jo": ("Primeira Epístola de S. João", "Novo"),
    "2jo": ("Segunda Epístolas de S. João", "Novo"),
    "3jo": ("Terceira Epístolas de S. João", "Novo"),
    "jd": ("Epístola de S. Judas", "Novo"),
    "ap": ("Apocalypse de S. João", "Novo")
}

# Criando mapa reverso para descobrir abreviações
REVERSE_MAP = {v[0]: k for k, v in BIBLE_MAP.items()}

class BibleService:
    def __init__(self) -> None:
        self._bible: List[Dict] = []
        self._books_info: List[BibleBookInfo] = []
        self._abbrev_map: Dict[str, Dict] = {}
        self.load_data()

    def load_data(self) -> None:
        """Carrega os dados da Bíblia em memória"""
        if settings.BIBLE_FILE.exists():
            try:
                with open(settings.BIBLE_FILE, "r", encoding="utf-8") as f:
                    self._bible = json.load(f)
                
                # Pré-calcular informações dos livros e mapeamento de abreviações
                for index, book in enumerate(self._bible):
                    raw_name = book["livro"]
                    chapters_count = len(book.get("capitulos", []))
                    
                    # Tentar encontrar a abreviação no mapa, ou gerar uma baseada no index/nome
                    abbrev = REVERSE_MAP.get(raw_name)
                    testament = "Antigo"
                    
                    if abbrev:
                        testament = BIBLE_MAP[abbrev][1]
                    else:
                        # Fallback se não mapeado explicitamente
                        abbrev = self._normalize_text(raw_name)[:3]
                        testament = "Novo" if index >= 46 else "Antigo"
                    
                    book_info = BibleBookInfo(
                        name=raw_name,
                        abbrev=abbrev,
                        chapters_count=chapters_count,
                        testament=testament
                    )
                    self._books_info.append(book_info)
                    
                    # Registrar mapeamentos para lookup rápido
                    self._abbrev_map[abbrev.lower()] = book
                    self._abbrev_map[self._normalize_text(raw_name)] = book
                    
                    # Mapear também nomes simplificados e comuns
                    simplified_names = [
                        raw_name.replace("Livro de ", "").replace("Livro do ", "").replace("Livro Primeiro de ", "").replace("Livro Segundo de ", "").replace("Livro Primeiro dos ", "").replace("Livro Segundo dos ", "").replace("Livro Primeiro das ", "").replace("Livro Segundo das ", "").replace("Profecia de ", "").replace("Evangelho segundo S. ", "").replace("Primeira Epístola a ", "").replace("Segunda Epístola a ", "").replace("Primeira Epístola de S. ", "").replace("Segunda Epístola de S. ", "").replace("Primeira Epístola aos ", "").replace("Segunda Epístola aos ", "").replace("Epístola de S. ", "").replace("Epístola a ", "").replace("Epístola aos ", "").replace("Apocalypse de S. ", "").replace("Trenos ou Lamentações de ", "").replace("Cânticos dos ", "")
                    ]
                    for name in simplified_names:
                        norm_name = self._normalize_text(name)
                        if norm_name:
                            self._abbrev_map[norm_name] = book

            except Exception as e:
                print(f"Erro ao carregar o arquivo da Bíblia: {e}")
                self._bible = []
        else:
            print(f"Aviso: Arquivo da Bíblia não encontrado em {settings.BIBLE_FILE}")
            self._bible = []

    def list_books(self) -> List[BibleBookInfo]:
        """Retorna as informações básicas de todos os 73 livros"""
        return self._books_info

    def get_book_info(self, book_abbrev_or_name: str) -> Optional[BibleBookInfo]:
        """Busca as informações básicas de um livro específico"""
        book = self._find_book(book_abbrev_or_name)
        if book:
            raw_name = book["livro"]
            for info in self._books_info:
                if info.name == raw_name:
                    return info
        return None

    def get_chapter(self, book_abbrev_or_name: str, chapter_num: int) -> Optional[BibleChapter]:
        """Retorna todos os versículos de um capítulo de um determinado livro"""
        book = self._find_book(book_abbrev_or_name)
        if not book:
            return None
        
        for cap in book.get("capitulos", []):
            # No JSON do Matos Soares o capítulo é representado por um número inteiro
            if cap.get("capitulo") == chapter_num:
                verses_list = []
                for v in cap.get("versiculos", []):
                    verses_list.append(BibleVerse(
                        number=v.get("numero"),
                        text=v.get("texto")
                    ))
                return BibleChapter(
                    chapter=chapter_num,
                    verses=verses_list
                )
        return None

    def get_verse(self, book_abbrev_or_name: str, chapter_num: int, verse_num: int) -> Optional[BibleVerse]:
        """Retorna o texto de um versículo específico"""
        chapter = self.get_chapter(book_abbrev_or_name, chapter_num)
        if not chapter:
            return None
        
        for v in chapter.verses:
            if v.number == verse_num:
                return v
        return None

    def search_text(self, query: str, limit: int = 50) -> List[BibleSearchResult]:
        """Pesquisa uma palavra ou frase em toda a Bíblia, retornando as ocorrências"""
        if not query or len(query.strip()) < 3:
            return []
        
        normalized_query = self._normalize_text(query)
        results = []
        
        for info in self._books_info:
            book = self._abbrev_map.get(info.abbrev.lower())
            if not book:
                continue
            
            for cap in book.get("capitulos", []):
                chapter_num = cap.get("capitulo")
                for v in cap.get("versiculos", []):
                    verse_num = v.get("numero")
                    verse_text = v.get("texto", "")
                    
                    if normalized_query in self._normalize_text(verse_text):
                        results.append(BibleSearchResult(
                            book=info.name,
                            abbrev=info.abbrev,
                            chapter=chapter_num,
                            verse=verse_num,
                            text=verse_text
                        ))
                        
                        if len(results) >= limit:
                            return results
                            
        return results

    def _find_book(self, search_term: str) -> Optional[Dict]:
        """Busca interna de livro por nome, abreviação ou nome simplificado"""
        if not search_term:
            return None
        
        normalized_term = self._normalize_text(search_term)
        
        # 1. Tentar busca exata no mapa de abreviações e termos indexados
        if normalized_term in self._abbrev_map:
            return self._abbrev_map[normalized_term]
            
        # 2. Busca parcial por prefixo nos nomes reais dos livros
        for book in self._bible:
            if self._normalize_text(book["livro"]).startswith(normalized_term):
                return book
                
        return None

    def _normalize_text(self, text: str) -> str:
        """Normaliza o texto para busca sem acentos e minúscula"""
        if not text:
            return ""
        text = text.lower()
        nfkd_form = unicodedata.normalize('NFKD', text)
        return "".join([c for c in nfkd_form if not unicodedata.combining(c)])

# Singleton global do serviço da Bíblia
bible_service = BibleService()
