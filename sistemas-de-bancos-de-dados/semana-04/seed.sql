-- ============================================================================
-- Carga Inicial (Seed) — CCAR (Agência de Carros de Luxo)
-- Dados fictícios coerentes com o catálogo da vitrine (C-Car/main/dados.py)
-- ============================================================================

PRAGMA foreign_keys = ON;

-- 1. Tabelas de domínio
INSERT INTO Cargo (id, nome) VALUES
    (1, 'Diretor Geral'),
    (2, 'Gerente de Vendas'),
    (3, 'Vendedor Sênior'),
    (4, 'Consultor de Vendas');

INSERT INTO Status_Carro (id, nome) VALUES
    (1, 'Disponível'),
    (2, 'Reservado'),
    (3, 'Vendido'),
    (4, 'Em Preparação');

INSERT INTO Forma_Pagamento (id, nome) VALUES
    (1, 'PIX'),
    (2, 'Transferência Bancária (TED)'),
    (3, 'Financiamento'),
    (4, 'Consórcio Contemplado');

-- 2. Funcionários (com hierarquia de chefia)
INSERT INTO Funcionario (cpf, nome, data_nascimento, email, data_admissao, salario, id_cargo, cpf_chefe) VALUES
    ('11111111101', 'Ricardo Alencar',  '1980-04-12', 'ricardo@ccar.com.br',  '2020-01-15', 22000.00, 1, NULL),
    ('22222222202', 'Mariana Duarte',   '1988-09-23', 'mariana@ccar.com.br',  '2021-06-01', 14500.00, 2, '11111111101'),
    ('33333333303', 'Lucas Vasconcelos','1994-02-18', 'lucas@ccar.com.br',    '2023-03-10',  8500.00, 3, '22222222202'),
    ('44444444404', 'Beatriz Nogueira', '1996-11-05', 'beatriz@ccar.com.br',  '2024-08-20',  7200.00, 4, '22222222202');

INSERT INTO Telefone_Funcionario (numero, cpf_funcionario) VALUES
    ('(22) 99900-1001', '11111111101'),
    ('(22) 99900-2002', '22222222202'),
    ('(22) 99900-3003', '33333333303'),
    ('(22) 98811-3003', '33333333303'),
    ('(22) 99900-4004', '44444444404');

-- 3. Especialização Vendedor
INSERT INTO Vendedor (cpf, percentual_comissao) VALUES
    ('33333333303', 2.50),
    ('44444444404', 2.00);

-- 4. Clientes
INSERT INTO Cliente (cpf, nome, data_nascimento, email) VALUES
    ('55555555505', 'Eduardo Monteiro', '1985-07-14', 'eduardo.monteiro@email.com'),
    ('66666666606', 'Fernanda Azevedo', '1991-03-29', 'fernanda.azevedo@email.com');

INSERT INTO Telefone_Cliente (numero, cpf_cliente) VALUES
    ('(21) 99123-4567', '55555555505'),
    ('(21) 98765-4321', '55555555505'),
    ('(22) 99234-5678', '66666666606');

-- 5. Estoque de Carros (os 5 modelos da vitrine CCAR)
INSERT INTO Carro (chassi, marca, modelo, ano, km, cor, qtd_de_donos, preco, id_status, categoria, imagem, texto_alternativo, slug) VALUES
    ('WP0AB2A90NS220001', 'Porsche',       '911 Carrera S',         2024, 1200, 'Prata GT',     1, 1280000.00, 1, 'Esportivo', 'img/carros/911.jpg',      'Porsche 911 Carrera S',         'porsche-911-carrera-s'),
    ('SCFRMFAW5MGL00002', 'Aston Martin',  'DB11 V8',               2023, 4500, 'Verde Racing', 1, 1650000.00, 1, 'Esportivo', 'img/carros/db11.jpg',     'Aston Martin DB11 V8',          'aston-martin-db11-v8'),
    ('W1K6G7GB5PA000003', 'Mercedes-Benz', 'Classe S 580',          2024,  800, 'Preto Obsid.', 0, 1190000.00, 3, 'Sedã',      'img/carros/classe-s.jpg', 'Mercedes-Benz Classe S 580',    'mercedes-classe-s-580'),
    ('ZAM24BMA0N0000004', 'Maserati',      'MC20',                  2024,  300, 'Branco Audace',0, 2950000.00, 1, 'Esportivo', 'img/carros/mc20.jpg',     'Maserati MC20',                 'maserati-mc20'),
    ('ZPBUA1ZL4PLA00005', 'Lamborghini',   'Urus Performante',      2024, 2100, 'Amarelo Giallo',1,3490000.00, 2, 'SUV',       'img/carros/urus.jpg',     'Lamborghini Urus Performante',  'lamborghini-urus-performante');

-- 6. Venda de exemplo (referente ao Mercedes-Benz Classe S 580 com status = Vendido)
INSERT INTO Venda (data, valor, percentual_comissao, id_forma_pagamento, cpf_cliente, cpf_vendedor, chassi_carro) VALUES
    ('2026-12-20', 1170000.00, 2.50, 2, '55555555505', '33333333303', 'W1K6G7GB5PA000003');
