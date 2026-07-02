import os
from pathlib import Path
from pydantic_settings import BaseSettings

# Define a pasta raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    PROJECT_NAME: str = "Ordinarium Prayers API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = ""
    
    # Caminhos para arquivos de dados
    DATA_PATH: Path = BASE_DIR / "data"
    PRAYERS_FILE: Path = DATA_PATH / "prayers.json"
    EXAMINATION_FILE: Path = DATA_PATH / "examination_of_conscience.json"
    BIBLE_FILE: Path = DATA_PATH / "biblia_matos_soares.json"

    class Config:
        case_sensitive = True

settings = Settings()
