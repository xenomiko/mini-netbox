
DELIMITER $$

-- BEFORE INSERT
CREATE TRIGGER check_link_insert
BEFORE INSERT ON links
FOR EACH ROW
BEGIN
    IF EXISTS (
        SELECT 1 FROM links
        WHERE interface_a_id IN (NEW.interface_a_id, NEW.interface_b_id)
           OR interface_b_id IN (NEW.interface_a_id, NEW.interface_b_id)
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Interface already linked';
    END IF;
END$$


-- BEFORE UPDATE
CREATE TRIGGER check_link_update
BEFORE UPDATE ON links
FOR EACH ROW
BEGIN
    IF EXISTS (
        SELECT 1 FROM links
        WHERE id <> OLD.id
          AND (
              interface_a_id IN (NEW.interface_a_id, NEW.interface_b_id)
              OR interface_b_id IN (NEW.interface_a_id, NEW.interface_b_id)
          )
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Interface already linked';
    END IF;
END$$

DELIMITER ;
