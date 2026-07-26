"""Conexão com o banco SQLite e inicialização do schema/seed."""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "loja.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"
SEED_PATH = BASE_DIR / "sql" / "seed.sql"


def conectar() -> sqlite3.Connection:
    """Abre uma conexão com o banco, com chaves estrangeiras habilitadas."""
    conexao = sqlite3.connect(DB_PATH)
    conexao.execute("PRAGMA foreign_keys = ON")
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco() -> None:
    """Cria o banco a partir do schema.sql e popula com o seed.sql,
    apenas na primeira execução (se o arquivo .db ainda não existir).
    """
    banco_ja_existe = DB_PATH.exists()
    if banco_ja_existe:
        return

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    try:
        schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        seed_sql = SEED_PATH.read_text(encoding="utf-8")
    except FileNotFoundError as erro:
        raise RuntimeError(
            f"Arquivo SQL não encontrado ao inicializar o banco: {erro}"
        ) from erro

    conexao = conectar()
    try:
        conexao.executescript(schema_sql)
        conexao.executescript(seed_sql)
        conexao.commit()
    except sqlite3.Error as erro:
        conexao.rollback()
        DB_PATH.unlink(missing_ok=True)
        raise RuntimeError(f"Erro ao criar/popular o banco de dados: {erro}") from erro
    finally:
        conexao.close()
