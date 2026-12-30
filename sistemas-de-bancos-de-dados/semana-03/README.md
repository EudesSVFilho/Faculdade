# Semana 03 — Diagrama Entidade-Relacionamento (DER)

Atividade: construção do **Diagrama Entidade-Relacionamento (DER)** conceitual da **CCAR** na notação **Peter Chen / brModelo**.

## Destaques da Modelagem

- **Sem chaves estrangeiras (`FK`) e sem tipos SQL** (estritamente conceitual).
- **Atributos multivalorados** (`telefone` em `Cliente` e `Funcionario`) representados em elipse dupla.
- **Especialização parcial (`é um`)**: `Vendedor ⊂ Funcionario` `(1,1)` → `(0,1)`.
- **Auto-relacionamento `supervisiona`** em `Funcionario` com papéis *chefe* `(0,N)` e *subordinado* `(0,1)`.
- **Cardinalidades `(min, max)`** explícitas em todos os relacionamentos.

## Diagrama

![DER Conceitual — CCAR (Peter Chen)](./der-ccar-peter-chen.svg)
