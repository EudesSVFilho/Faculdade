# Sistemas de Bancos de Dados — UERJ / IPRJ

Atividades semanais da disciplina de **Sistemas de Bancos de Dados** (Prof. Dener — Engenharia de Computação, UERJ/IPRJ), tendo como projeto temático a **CCAR (Agência de Carros de Luxo)**.

**Grupo:** Eudes Vieira, João Dias Stilben Teixeira, Ítalo Rosa e Geliel Galhardo.

---

## Atividades por Semana

| Semana | Atividade | Conteúdo |
| :--- | :--- | :--- |
| [`semana-01/`](./semana-01) | **Modelos de Banco de Dados (Cadastro de Alunos)** | Dois modelos (**Orientado a Objetos** com composição `Endereco` + métodos e **Modelo em Redes CODASYL** com múltiplos *owners*) + script SQL corrigido (`CHAR(12)` para matrícula UERJ). |
| [`semana-02/`](./semana-02) | **Modelo Conceitual e Lógico — CCAR** | Minimundo, regras de negócio, tabela de entidades/cardinalidades `(min, max)`, diagrama lógico relacional (`PNG`) e código-fonte editável (`.dbml`). |
| [`semana-03/`](./semana-03) | **Diagrama Entidade-Relacionamento (DER) — CCAR** | DER conceitual em notação **Peter Chen / brModelo** (`SVG`), com atributos multivalorados, especialização (`Vendedor ⊂ Funcionario`) e auto-relacionamento (`supervisiona`). |
| [`semana-04/`](./semana-04) | **Modelo Lógico e Físico — CCAR** | DDL SQLite completo (`schema.sql`) com `CHECK`, `UNIQUE` composto, políticas `ON DELETE` e índices, carga inicial (`seed.sql`) e consultas de validação (`queries_validacao.sql`). |
