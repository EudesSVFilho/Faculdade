# Semana 01 — Modelos de Banco de Dados (Cadastro de Alunos)

Atividade: criar um banco de dados de alunos com **nome aleatório**, **matrícula aleatória (padrão UERJ — 12 dígitos)**, **cidade** e **bairro**, utilizando **dois modelos** dentre os apresentados em aula.

## Arquivos

- [`modelos_banco_de_dados.pdf`](./modelos_banco_de_dados.pdf) — apresentação dos 16 alunos fictícios (distribuídos em 3 cidades: Nova Friburgo, Teresópolis e Cordeiro) em dois paradigmas:
  1. **Modelo Orientado a Objetos:** classe `Aluno` com atributos, métodos e composição com a classe `Endereco(cidade, bairro)`.
  2. **Modelo em Redes (CODASYL):** esquema em grafo onde cada `ALUNO` possui dois *owners* simultâneos (`BAIRRO_ALUNOS` e `CURSO_ALUNOS`), sem duplicação de chave estrangeira nos registros.
- [`modelo_relacional.sql`](./modelo_relacional.sql) — script SQL complementar com `matricula CHAR(12)` + validação `CHECK (length(matricula) = 12)` e carga dos 16 alunos (validado no SQLite).
