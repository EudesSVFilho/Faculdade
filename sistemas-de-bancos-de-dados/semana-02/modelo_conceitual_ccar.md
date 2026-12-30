# Semana 02 — Modelo Conceitual e Regras de Negócio (CCAR)

**Disciplina:** Banco de Dados — UERJ / IPRJ (Prof. Dener)  
**Integrantes:** João Dias Stilben Teixeira, Eudes Vieira, Ítalo Rosa, Geliel Galhardo  
**Tema:** **CCAR** — Agência de Carros de Luxo

---

## 1. Minimundo (Descrição do Domínio)

A **CCAR** é uma agência especializada na comercialização de veículos de luxo. O sistema de banco de dados deve gerenciar:

- O **cadastro de clientes** interessados ou compradores de veículos;
- O **quadro de funcionários**, seus cargos e a hierarquia interna de supervisão (chefia);
- A especialização de funcionários que atuam como **vendedores**, com percentual padrão de comissão;
- O **estoque de veículos** (identificados pelo número de chassi) e seu ciclo de status (Disponível, Reservado, Vendido, Manutenção);
- O **registro de vendas**, ligando cliente, vendedor, veículo, forma de pagamento e preservando o percentual de comissão vigente na data da transação.

---

## 2. Regras de Negócio

1. **Clientes:** cada cliente é identificado unicamente pelo `CPF` (11 dígitos), possui nome, data de nascimento, e-mail único (opcional) e pode ter **um ou mais telefones**.
2. **Funcionários e Cargos:** todo funcionário é identificado pelo `CPF`, possui dados cadastrais, data de admissão, salário (> 0), **um ou mais telefones** e ocupa exatamente **um cargo** (`Cargo`).
3. **Hierarquia (Auto-relacionamento):** um funcionário pode ser supervisionado por no máximo **um chefe** (também funcionário); o diretor/chefe máximo não possui superior (`0..1`). Um funcionário nunca pode ser chefe de si mesmo. Um chefe pode supervisionar zero ou vários subordinados (`0..N`).
4. **Especialização Vendedor:** todo vendedor **é obrigatoriamente um funcionário** (`1..1`), mas nem todo funcionário é vendedor (`0..1`). O vendedor possui um `percentual_comissao` padrão (ex.: `2.00%`).
5. **Carros e Status:** cada veículo é identificado pelo `chassi` (17 caracteres) e possui exatamente **um status** (`Status_Carro`). Os campos de vitrine (`categoria`, `imagem`, `texto_alternativo`, `slug`) apoiam a exibição no catálogo web e podem ser opcionais na entrada de estoque.
6. **Vendas:** cada venda envolve exatamente **um cliente**, **um vendedor**, **uma forma de pagamento** e **um carro**.
   - **Regra de unicidade do veículo:** na modelagem atual da CCAR, cada chassi é comercializado no máximo **uma vez** pela agência (`0..1` — venda única por chassi). *(Caso a agência passe a recomprar e revender veículos no futuro, a restrição `UNIQUE` em `chassi_carro` deverá ser removida.)*
   - **Histórico de comissão:** a tabela `Venda` armazena o `percentual_comissao` praticado na data da venda, garantindo que alterações futuras na comissão padrão do vendedor não alterem o histórico financeiro.

---

## 3. Entidades, Atributos e Cardinalidades (Conceitual)

| Entidade | Atributo Identificador | Principais Atributos | Observações Conceituais |
| :--- | :--- | :--- | :--- |
| **Cliente** | `cpf` | `nome`, `data_nascimento`, `email`, `{telefone}` | `telefone` é **multivalorado** no modelo conceitual |
| **Funcionario** | `cpf` | `nome`, `data_nascimento`, `email`, `data_admissao`, `salario`, `{telefone}` | Possui auto-relacionamento `supervisiona` |
| **Vendedor** | `cpf` (herdado) | `percentual_comissao` | **Especialização** parcial de `Funcionario` |
| **Cargo** | `id` | `nome` | Entidade de domínio |
| **Carro** | `chassi` | `marca`, `modelo`, `ano`, `km`, `cor`, `qtd_de_donos`, `preco`, `categoria` | Campos de vitrine web (`imagem`, `texto_alternativo`, `slug`) são auxiliares |
| **Status_Carro** | `id` | `nome` | Entidade de domínio (Disponível, Reservado, Vendido, etc.) |
| **Forma_Pagamento** | `id` | `nome` | Entidade de domínio (PIX, Transferência, Financiamento, etc.) |
| **Venda** | `id` | `data`, `valor`, `percentual_comissao` | Relaciona `Cliente`, `Vendedor`, `Carro` e `Forma_Pagamento` |

### Tabela de Relacionamentos e Cardinalidades `(min, max)`

| Relacionamento | Entidade A | Cardinalidade A → B | Entidade B | Cardinalidade B → A |
| :--- | :--- | :---: | :--- | :---: |
| **ocupa** | `Funcionario` | `(1, 1)` | `Cargo` | `(0, N)` |
| **supervisiona** | `Funcionario` (chefe) | `(0, N)` | `Funcionario` (subordinado) | `(0, 1)` |
| **é-um (especialização)** | `Vendedor` | `(1, 1)` | `Funcionario` | `(0, 1)` |
| **possui_status** | `Carro` | `(1, 1)` | `Status_Carro` | `(0, N)` |
| **realiza (compra)** | `Cliente` | `(0, N)` | `Venda` | `(1, 1)` |
| **efetua (venda)** | `Vendedor` | `(0, N)` | `Venda` | `(1, 1)` |
| **registra_veiculo** | `Carro` | `(0, 1)` | `Venda` | `(1, 1)` |
| **utiliza_pagamento** | `Forma_Pagamento` | `(0, N)` | `Venda` | `(1, 1)` |

---

## 4. Transição do Modelo Conceitual para o Modelo Lógico

- Atributos multivalorados `{telefone}` em `Cliente` e `Funcionario` foram normalizados (1FN) nas tabelas `Telefone_Cliente` e `Telefone_Funcionario`.
- Especialização `Vendedor` mapeada com **chave primária compartilhada** (`cpf` PK + FK para `Funcionario(cpf)`).
- Relacionamentos `1:N` mapeados com chave estrangeira no lado `N`.
- Relacionamento `1:1` (`Carro` ↔ `Venda`) mapeado com `chassi_carro` FK + `UNIQUE` em `Venda`.
- Arquivo fonte editável do Modelo Lógico disponível em [`modelo-logico-ccar.dbml`](./modelo-logico-ccar.dbml) (compatível com [dbdiagram.io](https://dbdiagram.io)).
