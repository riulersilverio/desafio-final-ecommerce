-- Dados de exemplo para a loja virtual.

INSERT INTO clientes (nome, email, cidade, data_cadastro) VALUES
    ('Ana Souza',     'ana.souza@email.com',     'Belo Horizonte', '2026-01-10'),
    ('Bruno Lima',    'bruno.lima@email.com',    'São Paulo',      '2026-01-15'),
    ('Carla Mendes',  'carla.mendes@email.com',  'Rio de Janeiro', '2026-02-02'),
    ('Diego Alves',   'diego.alves@email.com',   'Curitiba',       '2026-02-20'),
    ('Elisa Rocha',   'elisa.rocha@email.com',   'Belo Horizonte', '2026-03-05'),
    ('Fábio Torres',  'fabio.torres@email.com',  'Salvador',       '2026-03-18');

INSERT INTO produtos (nome, categoria, preco, estoque) VALUES
    ('Teclado Mecânico',       'Informática', 349.90, 40),
    ('Mouse Sem Fio',          'Informática', 89.90,  120),
    ('Monitor 27" 144Hz',      'Informática', 1599.00, 15),
    ('Cadeira Gamer',          'Móveis',      1199.00, 10),
    ('Headset Bluetooth',      'Áudio',       249.90, 60),
    ('Webcam Full HD',         'Informática', 179.90, 35),
    ('Mesa Digitalizadora',    'Informática', 599.00, 8),
    ('Suporte para Notebook',  'Acessórios',  99.90,  50);

INSERT INTO pedidos (id_cliente, data_pedido, status) VALUES
    (1, '2026-04-01', 'pago'),
    (2, '2026-04-03', 'enviado'),
    (1, '2026-04-10', 'pendente'),
    (3, '2026-04-12', 'pago'),
    (4, '2026-04-15', 'cancelado'),
    (5, '2026-04-18', 'pago'),
    (6, '2026-04-20', 'enviado'),
    (3, '2026-04-22', 'pendente');

-- preco_unitario replica o preço do produto no momento da venda.
INSERT INTO itens_pedido (id_pedido, id_produto, quantidade, preco_unitario) VALUES
    (1, 1, 1, 349.90),
    (1, 2, 1, 89.90),
    (2, 3, 1, 1599.00),
    (3, 5, 2, 249.90),
    (4, 4, 1, 1199.00),
    (4, 8, 1, 99.90),
    (5, 6, 1, 179.90),
    (6, 1, 2, 349.90),
    (6, 7, 1, 599.00),
    (7, 2, 3, 89.90),
    (7, 5, 1, 249.90),
    (8, 3, 1, 1599.00),
    (8, 4, 1, 1199.00);
