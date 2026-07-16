import sqlite3
from pathlib import Path

from config.settings import TRIBUNAIS

DB_PATH = Path("database") / "monitor.db"
DB_PATH.parent.mkdir(exist_ok=True)


def conectar():
    return sqlite3.connect(DB_PATH)


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    cpf TEXT UNIQUE,
    cnpj TEXT UNIQUE,
    oab TEXT,
    razao_social TEXT,
    nome_fantasia TEXT,
    email TEXT,
    telefone TEXT,
    observacoes TEXT,
    ativo INTEGER DEFAULT 1,
    data_cadastro TEXT DEFAULT CURRENT_TIMESTAMP
)
""")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS publicacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        processo TEXT,
        tribunal TEXT,
        cliente TEXT,
        data_publicacao TEXT,
        texto TEXT,
        resumo TEXT,
        prazo TEXT,
        urgencia TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS configuracoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chave TEXT UNIQUE,
        valor TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data_hora TEXT,
        nivel TEXT,
        mensagem TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tribunais (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sigla TEXT UNIQUE NOT NULL,
        nome TEXT NOT NULL,
        ativo INTEGER DEFAULT 1
    )
    """)

    conn.commit()
    conn.close()


def inserir_tribunais():
    conn = conectar()
    cursor = conn.cursor()

    dados = [(sigla, nome) for sigla, nome in TRIBUNAIS.items()]

    cursor.executemany("""
        INSERT OR IGNORE INTO tribunais (sigla, nome)
        VALUES (?, ?)
    """, dados)

    conn.commit()
    conn.close()