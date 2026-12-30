# Semana 04 — Modelo Lógico e Físico (CCAR)

Atividade: consolidação do **Modelo Lógico** e implementação do **Modelo Físico (DDL + DML)** em **SQLite** para a agência de carros de luxo **CCAR**.

## Arquivos

- [`modelo-relacional-ccar.png`](./modelo-relacional-ccar.png) — diagrama lógico relacional de referência (10 tabelas em 3FN).
- [`schema.sql`](./schema.sql) — DDL completo em SQLite com:
  - `PRAGMA foreign_keys = ON`;
  - Restrições de domínio `CHECK` (`length(cpf) = 11`, `length(chassi) = 17`, `salario > 0`, `preco > 0`, `km >= 0`, `qtd_de_donos >= 0`, `percentual_comissao` entre 0 e 100, bloqueio de auto-chefia `cpf_chefe <> cpf`);
  - `UNIQUE` composto em `Telefone_Cliente` e `Telefone_Funcionario`;
  - Políticas `ON DELETE` explícitas (`CASCADE`, `RESTRICT`, `SET NULL`);
  - 7 índices (`CREATE INDEX`) nas chaves estrangeiras e colunas de consulta frequente.
- [`seed.sql`](./seed.sql) — carga inicial com tabelas de domínio (`Cargo`, `Status_Carro`, `Forma_Pagamento`), hierarquia de funcionários, vendedores, clientes, os 5 modelos da vitrine CCAR e 1 venda de exemplo.
- [`queries_validacao.sql`](./queries_validacao.sql) — consultas de validação (vitrine disponível, auto-join de hierarquia chefe/subordinado e relatório de vendas com comissão calculada).

## Como testar localmente (SQLite)

```bash
sqlite3 ccar.db < schema.sql
sqlite3 ccar.db < seed.sql
sqlite3 ccar.db < queries_validacao.sql
```
