USE biblioteca_unb;

DROP TRIGGER IF EXISTS trg_emprestimo_conclui_reserva;

DELIMITER $$

CREATE TRIGGER trg_emprestimo_conclui_reserva
AFTER INSERT ON emprestimo
FOR EACH ROW
BEGIN
    UPDATE reserva
       SET status = 'concluida'
     WHERE id_acervo = NEW.id_acervo
       AND status = 'ativa'
       AND id = (
           SELECT id FROM (
               SELECT id FROM reserva
                WHERE id_acervo = NEW.id_acervo
                  AND status = 'ativa'
                ORDER BY data_reserva ASC
                LIMIT 1
           ) AS sub
       );

    UPDATE acervo SET disponivel = 0 WHERE id = NEW.id_acervo;
END$$

DELIMITER ;