-- ============================================================================
-- Consultas de Validação e Relatórios — CCAR (Semana 04)
-- ============================================================================

-- 1. Vitrine de carros disponíveis com status legível
SELECT c.marca, c.modelo, c.ano, c.categoria, c.preco, s.nome AS status
FROM Carro c
JOIN Status_Carro s ON s.id = c.id_status
WHERE s.nome = 'Disponível'
ORDER BY c.preco DESC;

-- 2. Hierarquia de funcionários (auto-join chefe -> subordinado)
SELECT f.nome AS funcionario,
       cg.nome AS cargo,
       COALESCE(ch.nome, '— (Topo da hierarquia)') AS chefe
FROM Funcionario f
JOIN Cargo cg ON cg.id = f.id_cargo
LEFT JOIN Funcionario ch ON ch.cpf = f.cpf_chefe
ORDER BY f.id_cargo, f.nome;

-- 3. Relatório de vendas com comissão calculada (usando o snapshot da data da venda)
SELECT v.id AS venda_id,
       v.data,
       cl.nome AS cliente,
       f.nome AS vendedor,
       ca.marca || ' ' || ca.modelo AS veiculo,
       fp.nome AS forma_pagamento,
       v.valor,
       v.percentual_comissao,
       ROUND(v.valor * (v.percentual_comissao / 100.0), 2) AS comissao_reais
FROM Venda v
JOIN Cliente cl        ON cl.cpf = v.cpf_cliente
JOIN Vendedor vd       ON vd.cpf = v.cpf_vendedor
JOIN Funcionario f     ON f.cpf = vd.cpf
JOIN Carro ca          ON ca.chassi = v.chassi_carro
JOIN Forma_Pagamento fp ON fp.id = v.id_forma_pagamento;
