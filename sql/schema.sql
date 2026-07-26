-- Schema da loja virtual: 4 tabelas relacionadas + 1 view de apoio.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente     INTEGER PRIMARY KEY AUTOINCREMENT,
    nome           TEXT NOT NULL,
    email          TEXT NOT NULL UNIQUE,
    cidade         TEXT,
    data_cadastro  TEXT NOT NULL DEFAULT (date('now'))
);

CREATE TABLE IF NOT EXISTS produtos (
    id_produto  INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT NOT NULL,
    categoria   TEXT,
    preco       REAL NOT NULL CHECK (preco >= 0),
    estoque     INTEGER NOT NULL DEFAULT 0 CHECK (estoque >= 0)
);

CREATE TABLE IF NOT EXISTS pedidos (
    id_pedido    INTEGER PRIMARY KEY AUTOINCREMENT,
    id_cliente   INTEGER NOT NULL,
    data_pedido  TEXT NOT NULL DEFAULT (date('now')),
    status       TEXT NOT NULL DEFAULT 'pendente'
                 CHECK (status IN ('pendente', 'pago', 'enviado', 'cancelado')),
    FOREIGN KEY (id_cliente) REFERENCES clientes (id_cliente)
);

-- preco_unitario é gravado no momento da venda: o preço do produto pode
-- mudar depois, mas o valor do pedido já feito não deve ser afetado.
CREATE TABLE IF NOT EXISTS itens_pedido (
    id_item         INTEGER PRIMARY KEY AUTOINCREMENT,
    id_pedido       INTEGER NOT NULL,
    id_produto      INTEGER NOT NULL,
    quantidade      INTEGER NOT NULL CHECK (quantidade > 0),
    preco_unitario  REAL NOT NULL CHECK (preco_unitario >= 0),
    FOREIGN KEY (id_pedido) REFERENCES pedidos (id_pedido),
    FOREIGN KEY (id_produto) REFERENCES produtos (id_produto)
);

-- View de apoio: total e cliente de cada pedido, combinando as 4 tabelas.
CREATE VIEW IF NOT EXISTS vw_resumo_pedidos AS
SELECT
    p.id_pedido,
    c.id_cliente,
    c.nome AS cliente,
    p.data_pedido,
    p.status,
    SUM(i.quantidade * i.preco_unitario) AS valor_total
FROM pedidos p
JOIN clientes c ON c.id_cliente = p.id_cliente
JOIN itens_pedido i ON i.id_pedido = p.id_pedido
GROUP BY p.id_pedido, c.id_cliente, c.nome, p.data_pedido, p.status;
