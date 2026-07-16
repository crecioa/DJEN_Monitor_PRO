"""
Configurações do DJEN Monitor PRO
"""

from pathlib import Path

# Diretório raiz
BASE_DIR = Path(__file__).resolve().parent.parent

# Pastas
DATABASE_DIR = BASE_DIR / "database"
LOGS_DIR = BASE_DIR / "logs"
RELATORIOS_DIR = BASE_DIR / "relatorios"
TEMP_DIR = BASE_DIR / "temp"

# Banco de dados
DATABASE_FILE = DATABASE_DIR / "monitor.db"

# Tribunais monitorados
TRIBUNAIS = {
    "TJDFT": "Tribunal de Justiça do Distrito Federal e Territórios",
    "TJGO": "Tribunal de Justiça do Estado de Goiás",
    "TJTO": "Tribunal de Justiça do Estado do Tocantins",
    "STF": "Supremo Tribunal Federal",
    "STJ": "Superior Tribunal de Justiça",
    "TST": "Tribunal Superior do Trabalho",
    "TSE": "Tribunal Superior Eleitoral",
    "STM": "Superior Tribunal Militar",
}

HORA_ATUALIZACAO = "07:00"