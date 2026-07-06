USE biblioteca_unb;

CREATE OR REPLACE VIEW vw_emprestimos_ativos AS
SELECT
    e.id AS emprestimo_id,
    u.nome AS usuario,
    a.titulo AS obra,
    e.data_emprestimo,
    e.data_devolucao_prevista,
    DATEDIFF(CURDATE(), e.data_devolucao_prevista) AS dias_atraso,
    e.status
FROM emprestimo e
JOIN usuario u ON e.id_usuario = u.id
JOIN acervo a ON e.id_acervo = a.id
WHERE e.status IN ('ativo', 'atrasado');


CREATE OR REPLACE VIEW vw_multas_pendentes AS
SELECT
    m.id AS multa_id,
    u.nome AS usuario,
    a.titulo AS obra,
    m.valor,
    m.data_pagamento,
    m.status
FROM multa m
JOIN emprestimo e ON m.id_emprestimo = e.id
JOIN usuario u ON e.id_usuario = u.id
JOIN acervo a ON e.id_acervo = a.id
WHERE m.status = 'pendente';