USE biblioteca_unb;

DROP PROCEDURE IF EXISTS sp_devolver_livro;

DELIMITER $$

CREATE PROCEDURE sp_devolver_livro(IN p_emprestimo_id INT)
BEGIN
    DECLARE v_data_prev DATE;
    DECLARE v_dias_atraso INT;
    DECLARE v_multa DECIMAL(8,2);
    DECLARE v_acervo_id INT;
   
    SELECT id_acervo, data_devolucao_prevista INTO v_acervo_id, v_data_prev
      FROM emprestimo WHERE id = p_emprestimo_id;
    
    UPDATE emprestimo
       SET data_devolucao_real = CURDATE(),
           status = 'devolvido'
     WHERE id = p_emprestimo_id;
    
    UPDATE acervo SET disponivel = 1 WHERE id = v_acervo_id;
    
    SET v_dias_atraso = DATEDIFF(CURDATE(), v_data_prev);
    
    IF v_dias_atraso > 0 THEN
        SET v_multa = v_dias_atraso * 0.90;
        INSERT INTO multa (id_emprestimo, valor, status)
        VALUES (p_emprestimo_id, v_multa, 'pendente')
        ON DUPLICATE KEY UPDATE valor = v_multa;
    END IF;
END$$

DELIMITER ;

DROP PROCEDURE IF EXISTS sp_pagar_multa;

DELIMITER $$

CREATE PROCEDURE sp_pagar_multa(IN p_multa_id INT)
BEGIN
    UPDATE multa
       SET status = 'pago',
           data_pagamento = CURDATE()
     WHERE id = p_multa_id;
END$$

DELIMITER ;