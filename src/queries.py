"""Consultas/relatórios da loja. Cada função recebe uma conexão sqlite3
e devolve uma lista de sqlite3.Row prontas para exibição ou exportação."""

import sqlite3


def listar_clientes(conexao: sqlite3.Connection) -> list[sqlite3.Row]:
    cursor = conexao.execute(
        "SELECT id_cliente, nome, email, cidade, data_cadastro "
        "FROM clientes ORDER BY nome"
    )
    return cursor.fetchall()


def listar_produtos(conexao: sqlite3.Connection) -> list[sqlite3.Row]:
    cursor = conexao.execute(
        "SELECT id_produto, nome, categoria, preco, estoque "
        "FROM produtos ORDER BY nome"
    )
    return cursor.fetchall()


def total_gasto_por_cliente(conexao: sqlite3.Connection) -> list[sqlite3.Row]:
    """JOIN clientes -> pedidos -> itens_pedido, GROUP BY cliente, SUM."""
    cursor = conexao.execute(
        """
        SELECT
            c.id_cliente,
            c.nome,
            SUM(i.quantidade * i.preco_unitario) AS total_gasto
        FROM clientes c
        JOIN pedidos p ON p.id_cliente = c.id_cliente
        JOIN itens_pedido i ON i.id_pedido = p.id_pedido
        WHERE p.status != 'cancelado'
        GROUP BY c.id_cliente, c.nome
        ORDER BY total_gasto DESC
        """
    )
    return cursor.fetchall()


def produtos_mais_vendidos(conexao: sqlite3.Connection) -> list[sqlite3.Row]:
    """JOIN itens_pedido -> produtos, GROUP BY produto, SUM, ordenado por quantidade."""
    cursor = conexao.execute(
        """
        SELECT
            pr.id_produto,
            pr.nome,
            SUM(i.quantidade) AS quantidade_vendida
        FROM itens_pedido i
        JOIN produtos pr ON pr.id_produto = i.id_produto
        JOIN pedidos pe ON pe.id_pedido = i.id_pedido
        WHERE pe.status != 'cancelado'
        GROUP BY pr.id_produto, pr.nome
        ORDER BY quantidade_vendida DESC
        """
    )
    return cursor.fetchall()


def pedidos_por_status(conexao: sqlite3.Connection, status: str | None = None) -> list[sqlite3.Row]:
    """GROUP BY status, COUNT. Se `status` for informado, filtra apenas ele (WHERE)."""
    if status:
        cursor = conexao.execute(
            "SELECT status, COUNT(*) AS quantidade_pedidos "
            "FROM pedidos WHERE status = ? GROUP BY status",
            (status,),
        )
    else:
        cursor = conexao.execute(
            "SELECT status, COUNT(*) AS quantidade_pedidos "
            "FROM pedidos GROUP BY status ORDER BY quantidade_pedidos DESC"
        )
    return cursor.fetchall()


def ticket_medio_por_cliente(conexao: sqlite3.Connection) -> list[sqlite3.Row]:
    """Usa a view vw_resumo_pedidos e AVG para calcular o ticket médio."""
    cursor = conexao.execute(
        """
        SELECT
            cliente,
            COUNT(*) AS total_pedidos,
            AVG(valor_total) AS ticket_medio
        FROM vw_resumo_pedidos
        GROUP BY cliente
        ORDER BY ticket_medio DESC
        """
    )
    return cursor.fetchall()
