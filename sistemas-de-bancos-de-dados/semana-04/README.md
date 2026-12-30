# Semana 04: Modelo Lógico e Físico (CCAR)

Implementação física em SQLite a partir do modelo lógico da CCAR.

## Arquivos

- [`modelo-relacional-ccar.png`](./modelo-relacional-ccar.png): diagrama lógico relacional (10 tabelas).
- [`schema.sql`](./schema.sql): criação das tabelas com chaves primárias, estrangeiras, restrições `CHECK`, `UNIQUE` nos telefones, políticas `ON DELETE` e índices.
- [`seed.sql`](./seed.sql): dados iniciais de cargos, status, formas de pagamento, funcionários, vendedores, clientes, carros e uma venda de exemplo.
- [`queries_validacao.sql`](./queries_validacao.sql): consultas de teste (estoque disponível, hierarquia de funcionários e relatório de vendas com comissão).

## Como rodar no SQLite

```bash
sqlite3 ccar.db < schema.sql
sqlite3 ccar.db < seed.sql
sqlite3 ccar.db < queries_validacao.sql
```
