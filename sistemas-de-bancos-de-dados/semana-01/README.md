# Semana 01: Modelos de Banco de Dados

Atividade de cadastro de alunos com nome, matrícula no padrão UERJ (12 dígitos), cidade e bairro, modelados em dois modelos vistos em aula.

## Arquivos

- [`modelos_banco_de_dados.pdf`](./modelos_banco_de_dados.pdf): 16 alunos fictícios (em Nova Friburgo, Teresópolis e Cordeiro) modelados em:
  1. Modelo Orientado a Objetos (classe `Aluno` com métodos e classe composta `Endereco`).
  2. Modelo em Redes (CODASYL), com dois *owners* por aluno (`BAIRRO_ALUNOS` e `CURSO_ALUNOS`).
- [`modelo_relacional.sql`](./modelo_relacional.sql): tabela `aluno` com `matricula CHAR(12)` e carga dos 16 registros em SQLite.
