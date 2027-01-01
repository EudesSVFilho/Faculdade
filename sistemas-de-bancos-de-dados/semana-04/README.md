# Semana 04: Modelo Lógico (MLD) e Modelo Físico (MFD)

Modelo lógico e implementação física em SQLite para a agência de carros de luxo CCAR, seguindo o padrão dos slides da disciplina (`SBD-Tópico2.pptx`, slides 13, 15 e 16).

## Arquivos

- [`mld-ccar.svg`](./mld-ccar.svg): diagrama do Modelo Lógico de Dados (chaves PK/FK sem tipos físicos).
- [`mfd-ccar.svg`](./mfd-ccar.svg): diagrama do Modelo Físico de Dados (tipos de dados SQLite, `NOT NULL`, `UNIQUE`, `[PK]`, `[PFK]` e `[FK]`).
- [`schema.sql`](./schema.sql): script DDL SQLite com chaves primárias, chaves estrangeiras, `CHECK`, `UNIQUE` composto nos telefones, políticas `ON DELETE` e índices.
- [`seed.sql`](./seed.sql): carga inicial de dados fictícios (cargos, status, formas de pagamento, funcionários, vendedores, clientes, carros e uma venda).
- [`queries_validacao.sql`](./queries_validacao.sql): consultas de validação (estoque disponível, hierarquia de funcionários e relatório de vendas com comissão).

## Modelo Físico (MFD)

![MFD da CCAR](./mfd-ccar.svg)

## Como testar no SQLite

```bash
sqlite3 ccar.db < schema.sql
sqlite3 ccar.db < seed.sql
sqlite3 ccar.db < queries_validacao.sql
```
