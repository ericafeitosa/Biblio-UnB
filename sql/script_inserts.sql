USE biblioteca_unb;

SET SQL_SAFE_UPDATES = 0;


INSERT IGNORE INTO editora (nome, cidade) VALUES
('Editora UnB', 'Brasília'),
('Companhia das Letras', 'São Paulo'),
('Atlas', 'São Paulo'),
('Elsevier', 'Rio de Janeiro'),
('Saraiva', 'São Paulo');


INSERT IGNORE INTO autor (nome, data_nasc) VALUES
('Clarice Lispector', '1920-12-10'),
('Machado de Assis', '1839-06-21'),
('Paulo Coelho', '1947-08-24'),
('Guimarães Rosa', '1908-06-27'),
('Graciliano Ramos', '1892-10-27');


INSERT IGNORE INTO categoria (nome) VALUES
('Ficção'),
('Ciência'),
('História'),
('Tecnologia'),
('Literatura Brasileira');


INSERT IGNORE INTO usuario (nome, email, telefone, tipo) VALUES
('Ana Silva', 'ana@unb.br', '61999990001', 'aluno'),
('Bruno Costa', 'bruno@unb.br', '61999990002', 'aluno'),
('Carla Melo', 'carla@unb.br', '61999990003', 'professor'),
('Diego Lima', 'diego@unb.br', '61999990004', 'aluno'),
('Eva Santos', 'eva@unb.br', '61999990005', 'professor');



INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora, disponivel)
SELECT * FROM (
    SELECT 'A Paixão Segundo G.H.' AS titulo, 1964 AS ano, 'livro' AS tipo, '978-8535900' AS isbn, 5 AS id_editora, 1 AS disponivel
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM acervo WHERE isbn = '978-8535900');

INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora, disponivel)
SELECT * FROM (
    SELECT 'Dom Casmurro' AS titulo, 1899 AS ano, 'livro' AS tipo, '978-8535901' AS isbn, 6 AS id_editora, 1 AS disponivel
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM acervo WHERE isbn = '978-8535901');

INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora, disponivel)
SELECT * FROM (
    SELECT 'O Alquimista' AS titulo, 1988 AS ano, 'livro' AS tipo, '978-8535902' AS isbn, 7 AS id_editora, 1 AS disponivel
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM acervo WHERE isbn = '978-8535902');

INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora, disponivel)
SELECT * FROM (
    SELECT 'Grande Sertão: Veredas' AS titulo, 1956 AS ano, 'livro' AS tipo, '978-8535903' AS isbn, 5 AS id_editora, 1 AS disponivel
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM acervo WHERE isbn = '978-8535903');

INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora, disponivel)
SELECT * FROM (
    SELECT 'Banco de Dados Relacionais' AS titulo, 2010 AS ano, 'livro' AS tipo, '978-8535904' AS isbn, 8 AS id_editora, 1 AS disponivel
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM acervo WHERE isbn = '978-8535904');


INSERT IGNORE INTO acervo_autor VALUES (1,1),(2,2),(3,3),(4,4),(5,5);
INSERT IGNORE INTO acervo_categoria VALUES (1,1),(2,5),(3,1),(4,5),(5,4);


INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista, status)
SELECT * FROM (
    SELECT 1 AS id_usuario, 3 AS id_acervo, CURDATE() AS data_emprestimo, DATE_ADD(CURDATE(), INTERVAL 14 DAY) AS data_devolucao_prevista, 'ativo' AS status
) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM emprestimo LIMIT 1);

INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista, status)
SELECT * FROM (
    SELECT 2 AS id_usuario, 4 AS id_acervo, CURDATE() AS data_emprestimo, DATE_ADD(CURDATE(), INTERVAL 14 DAY) AS data_devolucao_prevista, 'ativo' AS status
) AS tmp
WHERE (SELECT COUNT(*) FROM emprestimo) < 2;

INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista, status)
SELECT * FROM (
    SELECT 3 AS id_usuario, 5 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 15 DAY) AS data_emprestimo, DATE_SUB(CURDATE(), INTERVAL 1 DAY) AS data_devolucao_prevista, 'atrasado' AS status
) AS tmp
WHERE (SELECT COUNT(*) FROM emprestimo) < 3;

INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista, status)
SELECT * FROM (
    SELECT 4 AS id_usuario, 6 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 20 DAY) AS data_emprestimo, DATE_SUB(CURDATE(), INTERVAL 6 DAY) AS data_devolucao_prevista, 'devolvido' AS status
) AS tmp
WHERE (SELECT COUNT(*) FROM emprestimo) < 4;

INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista, status)
SELECT * FROM (
    SELECT 5 AS id_usuario, 7 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 10 DAY) AS data_emprestimo, DATE_ADD(CURDATE(), INTERVAL 4 DAY) AS data_devolucao_prevista, 'devolvido' AS status
) AS tmp
WHERE (SELECT COUNT(*) FROM emprestimo) < 5;


UPDATE acervo SET disponivel = 0 WHERE id IN (1,2,3);


INSERT INTO reserva (id_usuario, id_acervo, data_reserva, status)
SELECT * FROM (SELECT 1 AS id_usuario, 4 AS id_acervo, CURDATE() AS data_reserva, 'ativa' AS status) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM reserva LIMIT 1);

INSERT INTO reserva (id_usuario, id_acervo, data_reserva, status)
SELECT * FROM (SELECT 2 AS id_usuario, 5 AS id_acervo, CURDATE() AS data_reserva, 'ativa' AS status) AS tmp
WHERE (SELECT COUNT(*) FROM reserva) < 2;

INSERT INTO reserva (id_usuario, id_acervo, data_reserva, status)
SELECT * FROM (SELECT 3 AS id_usuario, 3 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 5 DAY) AS data_reserva, 'cancelada' AS status) AS tmp
WHERE (SELECT COUNT(*) FROM reserva) < 3;

INSERT INTO reserva (id_usuario, id_acervo, data_reserva, status)
SELECT * FROM (SELECT 4 AS id_usuario, 7 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 3 DAY) AS data_reserva, 'concluida' AS status) AS tmp
WHERE (SELECT COUNT(*) FROM reserva) < 4;

INSERT INTO reserva (id_usuario, id_acervo, data_reserva, status)
SELECT * FROM (SELECT 5 AS id_usuario, 6 AS id_acervo, DATE_SUB(CURDATE(), INTERVAL 2 DAY) AS data_reserva, 'ativa' AS status) AS tmp
WHERE (SELECT COUNT(*) FROM reserva) < 5;


INSERT INTO multa (id_emprestimo, valor, status)
SELECT * FROM (SELECT 3 AS id_emprestimo, 14.00 AS valor, 'pendente' AS status) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM multa WHERE id_emprestimo = 3);

INSERT INTO multa (id_emprestimo, valor, status)
SELECT * FROM (SELECT 4 AS id_emprestimo, 6.00 AS valor, 'pago' AS status) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM multa WHERE id_emprestimo = 4);

INSERT INTO multa (id_emprestimo, valor, status)
SELECT * FROM (SELECT 5 AS id_emprestimo, 0.00 AS valor, 'pago' AS status) AS tmp
WHERE NOT EXISTS (SELECT 1 FROM multa WHERE id_emprestimo = 5);


UPDATE acervo
SET disponivel = 1
WHERE id IN (
    SELECT id FROM (
        SELECT a.id
        FROM acervo a
        WHERE a.disponivel = 0
          AND NOT EXISTS (
              SELECT 1 FROM emprestimo e
              WHERE e.id_acervo = a.id
                AND e.status IN ('ativo','atrasado')
          )
    ) AS sub
);


SET SQL_SAFE_UPDATES = 1;