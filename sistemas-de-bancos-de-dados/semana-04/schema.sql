-- ============================================================================
-- Banco de dados da CCAR (SQLite) — Modelo Físico Melhorado (Semana 04)
-- Melhorias sobre C-Car/main/schema.sql:
--   1. Restrições CHECK de domínio (CPF 11 chars, chassi 17 chars, salário > 0,
--      preço > 0, km >= 0, qtd_de_donos >= 0, ano válido, comissão 0..100%,
--      impedir auto-chefia cpf_chefe <> cpf).
--   2. UNIQUE composto nos telefones para impedir número repetido por pessoa.
--   3. Políticas ON DELETE explícitas (CASCADE nos telefones; RESTRICT nas vendas
--      e tabelas de domínio para proteger integridade histórica).
--   4. Atributos puramente de vitrine web (imagem, texto_alternativo, slug)
--      flexibilizados para permitir cadastro de carro antes de subir fotos.
--   5. Índices explícitos nas FKs e colunas de consulta frequente.
-- ============================================================================

PRAGMA foreign_keys = ON;

-- ================= PESSOAS =================

CREATE TABLE Cliente (
    cpf             CHAR(11)     NOT NULL PRIMARY KEY CHECK (length(cpf) = 11),
    nome            VARCHAR(100) NOT NULL,
    data_nascimento DATE         NOT NULL,
    email           VARCHAR(100) UNIQUE
);

CREATE TABLE Telefone_Cliente (
    id          INTEGER     PRIMARY KEY AUTOINCREMENT,
    numero      VARCHAR(15) NOT NULL,
    cpf_cliente CHAR(11)    NOT NULL,
    UNIQUE (cpf_cliente, numero),
    FOREIGN KEY (cpf_cliente) REFERENCES Cliente(cpf) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Cargo (
    id   INTEGER     PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE Funcionario (
    cpf             CHAR(11)      NOT NULL PRIMARY KEY CHECK (length(cpf) = 11),
    nome            VARCHAR(100)  NOT NULL,
    data_nascimento DATE          NOT NULL,
    email           VARCHAR(100)  UNIQUE,
    data_admissao   DATE          NOT NULL,
    salario         DECIMAL(10,2) NOT NULL CHECK (salario > 0),
    id_cargo        INTEGER       NOT NULL,
    cpf_chefe       CHAR(11)      CHECK (cpf_chefe IS NULL OR (length(cpf_chefe) = 11 AND cpf_chefe <> cpf)),
    FOREIGN KEY (id_cargo)  REFERENCES Cargo(id) ON DELETE RESTRICT,
    FOREIGN KEY (cpf_chefe) REFERENCES Funcionario(cpf) ON DELETE SET NULL ON UPDATE CASCADE
);

CREATE TABLE Telefone_Funcionario (
    id              INTEGER     PRIMARY KEY AUTOINCREMENT,
    numero          VARCHAR(15) NOT NULL,
    cpf_funcionario CHAR(11)    NOT NULL,
    UNIQUE (cpf_funcionario, numero),
    FOREIGN KEY (cpf_funcionario) REFERENCES Funcionario(cpf) ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Vendedor (
    cpf                 CHAR(11)     NOT NULL PRIMARY KEY CHECK (length(cpf) = 11),
    percentual_comissao DECIMAL(5,2) NOT NULL DEFAULT 2.00 CHECK (percentual_comissao >= 0 AND percentual_comissao <= 100),
    FOREIGN KEY (cpf) REFERENCES Funcionario(cpf) ON DELETE CASCADE ON UPDATE CASCADE
);

-- ================= ESTOQUE =================

CREATE TABLE Status_Carro (
    id   INTEGER     PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE Carro (
    chassi            CHAR(17)      NOT NULL PRIMARY KEY CHECK (length(chassi) = 17),
    marca             VARCHAR(50)   NOT NULL,
    modelo            VARCHAR(100)  NOT NULL,
    ano               INTEGER       NOT NULL CHECK (ano >= 1900 AND ano <= 2100),
    km                INTEGER       NOT NULL DEFAULT 0 CHECK (km >= 0),
    cor               VARCHAR(30),
    qtd_de_donos      INTEGER       NOT NULL DEFAULT 0 CHECK (qtd_de_donos >= 0),
    preco             DECIMAL(12,2) NOT NULL CHECK (preco > 0),
    id_status         INTEGER       NOT NULL,
    -- Campos auxiliares da vitrine web
    categoria         VARCHAR(30)   NOT NULL,
    imagem            VARCHAR(200),
    texto_alternativo VARCHAR(200),
    slug              VARCHAR(100)  UNIQUE,
    FOREIGN KEY (id_status) REFERENCES Status_Carro(id) ON DELETE RESTRICT
);

-- ================= VENDAS =================

CREATE TABLE Forma_Pagamento (
    id   INTEGER     PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(30) NOT NULL UNIQUE
);

CREATE TABLE Venda (
    id                  INTEGER       PRIMARY KEY AUTOINCREMENT,
    data                DATE          NOT NULL,
    valor               DECIMAL(12,2) NOT NULL CHECK (valor > 0),
    percentual_comissao DECIMAL(5,2)  NOT NULL CHECK (percentual_comissao >= 0 AND percentual_comissao <= 100),
    id_forma_pagamento  INTEGER       NOT NULL,
    cpf_cliente         CHAR(11)      NOT NULL,
    cpf_vendedor        CHAR(11)      NOT NULL,
    chassi_carro        CHAR(17)      NOT NULL UNIQUE, -- cada chassi é vendido uma vez pela agência
    FOREIGN KEY (id_forma_pagamento) REFERENCES Forma_Pagamento(id) ON DELETE RESTRICT,
    FOREIGN KEY (cpf_cliente)        REFERENCES Cliente(cpf)        ON DELETE RESTRICT,
    FOREIGN KEY (cpf_vendedor)       REFERENCES Vendedor(cpf)       ON DELETE RESTRICT,
    FOREIGN KEY (chassi_carro)       REFERENCES Carro(chassi)       ON DELETE RESTRICT
);

-- ================= ÍNDICES =================

CREATE INDEX idx_funcionario_cargo    ON Funcionario(id_cargo);
CREATE INDEX idx_funcionario_chefe    ON Funcionario(cpf_chefe);
CREATE INDEX idx_carro_status         ON Carro(id_status);
CREATE INDEX idx_carro_marca_cat      ON Carro(marca, categoria);
CREATE INDEX idx_venda_data           ON Venda(data);
CREATE INDEX idx_venda_cliente        ON Venda(cpf_cliente);
CREATE INDEX idx_venda_vendedor       ON Venda(cpf_vendedor);
