-- Semana 01: tabela de alunos (SQLite)
-- Matricula UERJ tem 12 digitos, por isso o tipo e CHAR(12).

CREATE TABLE aluno (
    matricula CHAR(12)     PRIMARY KEY CHECK (length(matricula) = 12),
    nome      VARCHAR(100) NOT NULL,
    cidade    VARCHAR(100) NOT NULL,
    bairro    VARCHAR(100) NOT NULL
);

INSERT INTO aluno (matricula, nome, cidade, bairro) VALUES
    ('202610100101', 'Ana Clara Martins',       'Nova Friburgo', 'Centro'),
    ('202610100112', 'Bruno Henrique Souza',    'Nova Friburgo', 'Olaria'),
    ('202610100123', 'Camila Ferreira Costa',   'Nova Friburgo', 'Cônego'),
    ('202610100134', 'Daniel Oliveira Ribeiro', 'Nova Friburgo', 'Braunes'),
    ('202610100145', 'Eduarda Santos Almeida',  'Nova Friburgo', 'Duas Pedras'),
    ('202610100156', 'Felipe Carvalho Lima',    'Nova Friburgo', 'Cordoeira'),
    ('202610100167', 'Gabriela Mendes Rocha',   'Nova Friburgo', 'Cascatinha'),
    ('202610100178', 'Heitor Nunes Barbosa',    'Nova Friburgo', 'Conselheiro Paulino'),
    ('202610100189', 'Isabela Duarte Freitas',  'Nova Friburgo', 'Centro'),
    ('202610100190', 'João Pedro Azevedo',      'Nova Friburgo', 'Olaria'),
    ('202610100201', 'Larissa Gomes Teixeira',  'Teresópolis',   'Várzea'),
    ('202610100212', 'Matheus Cardoso Vieira',  'Teresópolis',   'Alto'),
    ('202610100223', 'Nicole Pereira Moreira',  'Teresópolis',   'Agriões'),
    ('202610100234', 'Rafael Batista Cunha',    'Cordeiro',      'Centro'),
    ('202610100245', 'Sofia Rodrigues Melo',    'Cordeiro',      'Retiro Poético'),
    ('202610100256', 'Thiago Fernandes Pinto',  'Nova Friburgo', 'Conselheiro Paulino');

SELECT cidade, COUNT(*) AS total_alunos
FROM aluno
GROUP BY cidade
ORDER BY total_alunos DESC;
