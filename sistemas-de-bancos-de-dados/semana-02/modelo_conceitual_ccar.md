# Semana 02: Modelo Conceitual e Regras de Negócio (CCAR)

Disciplina: Sistemas de Bancos de Dados (UERJ / IPRJ, Prof. Dener)  
Grupo: João Dias Stilben Teixeira, Eudes Vieira, Ítalo Rosa e Geliel Galhardo  
Tema: CCAR (Agência de Carros de Luxo)

## 1. Descrição do domínio

A CCAR é uma agência focada na venda de carros de luxo. O banco de dados guarda:

- Cadastro de clientes;
- Funcionários, cargos e a hierarquia de chefia entre funcionários;
- Vendedores (funcionários que recebem comissão por venda);
- Estoque de carros identificados pelo chassi, junto com o status de cada veículo (Disponível, Reservado, Vendido, Em Preparação);
- Registro das vendas, ligando cliente, vendedor, carro, forma de pagamento e o percentual de comissão válido no dia da venda.

## 2. Regras de negócio

1. Cada cliente é identificado pelo `cpf` (11 dígitos), tem nome, data de nascimento, e-mail único (opcional) e pode ter um ou mais telefones.
2. Todo funcionário é identificado pelo `cpf`, tem nome, data de nascimento, e-mail único, data de admissão, salário positivo, um ou mais telefones e ocupa exatamente um cargo.
3. Um funcionário pode responder a no máximo um chefe (outro funcionário). Quem está no topo da hierarquia fica sem chefe (`NULL`). Nenhum funcionário pode ser chefe de si mesmo.
4. Todo vendedor é obrigatoriamente um funcionário `(1,1)`, mas nem todo funcionário é vendedor `(0,1)`. Cada vendedor tem um `percentual_comissao` padrão.
5. Cada carro é identificado pelo `chassi` (17 caracteres) e tem um status (`Status_Carro`). Campos usados apenas na vitrine do site (`imagem`, `texto_alternativo`, `slug`) ficam opcionais no cadastro de estoque.
6. Cada venda envolve um cliente, um vendedor, uma forma de pagamento e um carro:
   - Na modelagem atual, cada chassi é vendido no máximo uma vez pela agência (`chassi_carro` único). Se no futuro a agência passar a recomprar e revender veículos, basta remover essa restrição `UNIQUE`.
   - A tabela `Venda` salva o `percentual_comissao` aplicado na data da venda para que mudanças futuras no cadastro do vendedor não alterem o histórico.

## 3. Entidades e atributos (conceitual)

| Entidade | Identificador | Atributos | Observação |
| :--- | :--- | :--- | :--- |
| Cliente | `cpf` | `nome`, `data_nascimento`, `email`, `{telefone}` | `telefone` é multivalorado |
| Funcionario | `cpf` | `nome`, `data_nascimento`, `email`, `data_admissao`, `salario`, `{telefone}` | Auto-relacionamento `supervisiona` |
| Vendedor | `cpf` (herdado) | `percentual_comissao` | Especialização de `Funcionario` |
| Cargo | `id` | `nome` | Tabela de domínio |
| Carro | `chassi` | `marca`, `modelo`, `ano`, `km`, `cor`, `qtd_de_donos`, `preco`, `categoria` | Campos de vitrine são auxiliares |
| Status_Carro | `id` | `nome` | Tabela de domínio |
| Forma_Pagamento | `id` | `nome` | Tabela de domínio |
| Venda | `id` | `data`, `valor`, `percentual_comissao` | Liga cliente, vendedor, carro e pagamento |

## 4. Relacionamentos e cardinalidades

| Relacionamento | Entidade A | Cardinalidade (A para B) | Entidade B | Cardinalidade (B para A) |
| :--- | :--- | :---: | :--- | :---: |
| ocupa | Funcionario | (1, 1) | Cargo | (0, N) |
| supervisiona | Funcionario (chefe) | (0, N) | Funcionario (subordinado) | (0, 1) |
| é um | Vendedor | (1, 1) | Funcionario | (0, 1) |
| possui | Carro | (1, 1) | Status_Carro | (0, N) |
| realiza | Cliente | (0, N) | Venda | (1, 1) |
| efetua | Vendedor | (0, N) | Venda | (1, 1) |
| registra | Carro | (0, 1) | Venda | (1, 1) |
| utiliza | Forma_Pagamento | (0, N) | Venda | (1, 1) |

## 5. Passagem para o modelo lógico

- Os atributos multivalorados `{telefone}` de `Cliente` e `Funcionario` viram as tabelas `Telefone_Cliente` e `Telefone_Funcionario`.
- A especialização `Vendedor` usa chave primária compartilhada (`cpf` como PK e FK para `Funcionario`).
- Relacionamentos `1:N` recebem chave estrangeira no lado `N`.
- O relacionamento `1:1` entre `Carro` e `Venda` usa `chassi_carro` como FK com `UNIQUE` em `Venda`.
- O código-fonte editável do modelo lógico está em [`modelo-logico-ccar.dbml`](./modelo-logico-ccar.dbml).
