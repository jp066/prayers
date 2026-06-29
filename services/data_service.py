import json
import random
import unicodedata
from typing import List, Optional
from apps.prayers.core.config import settings
from apps.prayers.models.schemas import Prayer, ExaminationCategory

class DataService:
    def __init__(self) -> None:
        self._prayers: List[Prayer] = []
        self._examination: List[ExaminationCategory] = []
        self.load_data()

    def load_data(self) -> None:
        """Carrega todos os dados JSON em memória"""
        # Carregar Orações
        if settings.PRAYERS_FILE.exists():
            with open(settings.PRAYERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._prayers = [Prayer(**p) for p in data]
        else:
            print(f"Aviso: Arquivo de orações não encontrado em {settings.PRAYERS_FILE}")
            self._prayers = []

        # Carregar Exame de Consciência
        if settings.EXAMINATION_FILE.exists():
            with open(settings.EXAMINATION_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._examination = [ExaminationCategory(**e) for e in data]
        else:
            print(f"Aviso: Arquivo de exame de consciência não encontrado em {settings.EXAMINATION_FILE}")
            self._examination = []

    def get_prayers(self, category: Optional[str] = None) -> List[Prayer]:
        """Retorna a lista de orações, opcionalmente filtrada por categoria"""
        if category:
            normalized_cat = self._normalize_text(category)
            return [
                p for p in self._prayers 
                if self._normalize_text(p.category) == normalized_cat
            ]
        return self._prayers

    def get_prayer_by_slug(self, slug: str) -> Optional[Prayer]:
        """Retorna uma oração específica baseada em seu slug único"""
        for p in self._prayers:
            if p.slug.lower() == slug.lower():
                return p
        return None

    def search_prayers(self, query: str) -> List[Prayer]:
        """Busca orações que contenham o termo de busca no título, texto ou categoria (case-insensitive)"""
        if not query:
            return []
        normalized_query = self._normalize_text(query)
        results = []
        for p in self._prayers:
            if (normalized_query in self._normalize_text(p.title) or
                normalized_query in self._normalize_text(p.text) or
                normalized_query in self._normalize_text(p.category)):
                results.append(p)
        return results

    def get_random_prayer(self) -> Optional[Prayer]:
        """Retorna uma oração aleatória"""
        if not self._prayers:
            return None
        return random.choice(self._prayers)

    def get_examination(self) -> List[ExaminationCategory]:
        """Retorna o exame de consciência completo"""
        return self._examination

    def get_examination_categories(self) -> List[str]:
        """Retorna apenas os nomes das categorias do exame de consciência"""
        return [e.category for e in self._examination]

    def get_examination_by_category(self, category_name: str) -> Optional[ExaminationCategory]:
        """Retorna as perguntas de uma categoria específica do exame de consciência"""
        normalized_cat = self._normalize_text(category_name)
        for e in self._examination:
            if self._normalize_text(e.category) == normalized_cat:
                return e
        return None

    def _normalize_text(self, text: str) -> str:
        """Normaliza o texto para busca case-insensitive e sem acentos"""
        if not text:
            return ""
        # Converter para minúsculo
        text = text.lower()
        # Remover acentuação
        nfkd_form = unicodedata.normalize('NFKD', text)
        return "".join([c for c in nfkd_form if not unicodedata.combining(c)])

# Instância global singleton do serviço de dados
data_service = DataService()
