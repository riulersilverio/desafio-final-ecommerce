"""Menu de terminal da loja virtual."""

import csv
import sqlite3
from pathlib import Path

import database
import queries

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

RELATORIOS = {
    "1": ("Listar clientes", queries.listar_clientes),
    "2": ("Listar produtos", queries.listar_produtos),
    "3": ("Total gasto por cliente", queries.total_gasto_por_cliente),
    "4": ("Produtos mais vendidos", queries.produtos_mais_vendidos),
    "5": ("Pedidos por status", queries.pedidos_por_status),
    "6": ("Ticket médio por cliente", queries.ticket_medio_por_cliente),
}


def exibir_menu() -> None:
    print("\n=== Loja Virtual — Relatórios ===")
    for chave, (titulo, _funcao) in RELATORIOS.items():
        print(f"{chave}. {titulo}")
    print("0. Sair")


def imprimir_tabela(linhas: list[sqlite3.Row]) -> None:
    if not linhas:
        print("Nenhum resultado encontrado.")
        return

    colunas = linhas[0].keys()
    larguras = [
        max(len(str(col)), max(len(str(linha[col])) for linha in linhas))
        for col in colunas
    ]

    cabecalho = " | ".join(col.ljust(larguras[i]) for i, col in enumerate(colunas))
    print(cabecalho)
    print("-" * len(cabecalho))
    for linha in linhas:
        print(" | ".join(str(linha[col]).ljust(larguras[i]) for i, col in enumerate(colunas)))


def exportar_csv(linhas: list[sqlite3.Row], nome_arquivo: str) -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    caminho = DATA_DIR / nome_arquivo

    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        if linhas:
            escritor.writerow(linhas[0].keys())
            for linha in linhas:
                escritor.writerow(tuple(linha))

    return caminho


def executar_relatorio(conexao: sqlite3.Connection, chave: str) -> None:
    titulo, funcao = RELATORIOS[chave]
    print(f"\n--- {titulo} ---")

    if funcao is queries.pedidos_por_status:
        status = input(
            "Filtrar por status (pendente/pago/enviado/cancelado) ou Enter para todos: "
        ).strip()
        linhas = funcao(conexao, status or None)
    else:
        linhas = funcao(conexao)

    imprimir_tabela(linhas)

    resposta = input("\nExportar este relatório para CSV? (s/n): ").strip().lower()
    if resposta == "s":
        nome_arquivo = f"relatorio_{chave}_{titulo.lower().replace(' ', '_')}.csv"
        caminho = exportar_csv(linhas, nome_arquivo)
        print(f"Relatório exportado para: {caminho}")


def main() -> None:
    try:
        database.inicializar_banco()
    except RuntimeError as erro:
        print(f"Não foi possível preparar o banco de dados: {erro}")
        return

    conexao = database.conectar()
    try:
        while True:
            exibir_menu()
            escolha = input("Escolha uma opção: ").strip()

            if escolha == "0":
                print("Até mais!")
                break

            if escolha not in RELATORIOS:
                print("Opção inválida. Tente novamente.")
                continue

            try:
                executar_relatorio(conexao, escolha)
            except sqlite3.Error as erro:
                print(f"Erro ao consultar o banco de dados: {erro}")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
