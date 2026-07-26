# Desafio Final — Loja Virtual (Engenharia de Dados Jr)

Aplicação de terminal para uma loja virtual, com dados persistidos em SQLite e relatórios gerados em Python. Projeto final da trilha de Engenharia de Dados Jr.

## O que o projeto faz

- Modela uma loja simples com 4 tabelas relacionadas: `clientes`, `produtos`, `pedidos` e `itens_pedido`.
- Popula o banco automaticamente com dados de exemplo na primeira execução.
- Oferece um menu de terminal com relatórios que usam `JOIN`, `WHERE`, `GROUP BY` e funções de agregação (`SUM`, `COUNT`, `AVG`), incluindo uma consulta baseada em uma `VIEW`.
- Permite exportar qualquer relatório exibido para um arquivo CSV.

## Estrutura de pastas

```
desafio-final-ecommerce/
├── sql/
│   ├── schema.sql      # criação das tabelas e da view
│   └── seed.sql        # dados de exemplo
├── src/
│   ├── database.py     # conexão sqlite3 e inicialização do banco
│   ├── queries.py      # uma função por relatório/consulta
│   └── main.py          # menu de terminal
├── data/                # banco (loja.db) e CSVs exportados (gerados em tempo de execução)
├── requirements.txt
└── .gitignore
```

## Modelo de dados

- **clientes** (`id_cliente` PK) — dados cadastrais do cliente.
- **produtos** (`id_produto` PK) — catálogo de produtos, com preço e estoque.
- **pedidos** (`id_pedido` PK, `id_cliente` FK) — um pedido feito por um cliente, com status (`pendente`, `pago`, `enviado`, `cancelado`).
- **itens_pedido** (`id_item` PK, `id_pedido` FK, `id_produto` FK) — os itens de cada pedido. O preço é gravado no momento da venda (`preco_unitario`), para não ser afetado caso o preço do produto mude depois.
- **vw_resumo_pedidos** (view) — junta as 4 tabelas para calcular o valor total de cada pedido.

## Como rodar

Pré-requisito: Python 3.10+ (usa apenas a biblioteca padrão, sem dependências externas).

```bash
# 1. Criar e ativar o ambiente virtual
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/Mac
source .venv/bin/activate

# 2. Instalar dependências (nenhuma é necessária hoje, mas o passo fica documentado)
pip install -r requirements.txt

# 3. Rodar a aplicação
python src/main.py
```

Na primeira execução, o banco `data/loja.db` é criado automaticamente a partir de `sql/schema.sql` e populado com `sql/seed.sql`. Nas execuções seguintes, o banco já existente é reaproveitado.

## Relatórios disponíveis no menu

1. Listar clientes
2. Listar produtos
3. Total gasto por cliente (`JOIN` + `GROUP BY` + `SUM`)
4. Produtos mais vendidos (`JOIN` + `GROUP BY` + `SUM`)
5. Pedidos por status, com filtro opcional (`GROUP BY` + `COUNT`, `WHERE`)
6. Ticket médio por cliente, usando a view `vw_resumo_pedidos` (`AVG`)

Após exibir qualquer relatório, o menu pergunta se você deseja exportá-lo para CSV (salvo em `data/`).

## Fluxo de desenvolvimento (Git/GitHub)

O projeto foi desenvolvido em branches de feature, cada uma integrada à `main` via Pull Request:

- `feature/banco-de-dados` — schema, seed e módulo de conexão.
- `feature/consultas` — funções de relatório.
- `feature/menu` — menu de terminal, exportação CSV e documentação final.
