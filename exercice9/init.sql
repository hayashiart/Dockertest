USE clienthub;

CREATE TABLE IF NOT EXISTS clients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100)
);

INSERT INTO clients (nom) VALUES 
('client1'), ('client2'), ('client3');