SET SQL_SAFE_UPDATES = 0;

CREATE DATABASE IF NOT EXISTS biblioteca_unb
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE biblioteca_unb;

CREATE TABLE IF NOT EXISTS editora (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    cidade VARCHAR(80),
    pais VARCHAR(60) DEFAULT 'Brasil'
);

CREATE TABLE IF NOT EXISTS autor (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    data_nasc DATE
);

CREATE TABLE IF NOT EXISTS categoria (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS usuario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    telefone VARCHAR(20),
    tipo ENUM('aluno','professor') DEFAULT 'aluno',
    foto LONGBLOB,
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS acervo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    ano INT,
    tipo ENUM('livro','artigo','tese','periodico') DEFAULT 'livro',
    isbn VARCHAR(20),
    id_editora INT,
    disponivel TINYINT(1) DEFAULT 1,
    FOREIGN KEY (id_editora) REFERENCES editora(id) ON DELETE SET NULL
);

-- tabela de relacionamento n:n acervo autor
CREATE TABLE IF NOT EXISTS acervo_autor (
    id_acervo INT NOT NULL,
    id_autor  INT NOT NULL,
    PRIMARY KEY (id_acervo, id_autor),
    FOREIGN KEY (id_acervo) REFERENCES acervo(id) ON DELETE CASCADE,
    FOREIGN KEY (id_autor)  REFERENCES autor(id)  ON DELETE CASCADE
);

-- tabela de relacionamento n:n acervo categoria
CREATE TABLE IF NOT EXISTS acervo_categoria (
    id_acervo INT NOT NULL,
    id_categoria INT NOT NULL,
    PRIMARY KEY (id_acervo, id_categoria),
    FOREIGN KEY (id_acervo) REFERENCES acervo(id)    ON DELETE CASCADE,
    FOREIGN KEY (id_categoria) REFERENCES categoria(id) ON DELETE CASCADE
);


CREATE TABLE IF NOT EXISTS emprestimo (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_acervo INT NOT NULL,
    data_emprestimo DATE NOT NULL DEFAULT (CURDATE()),
    data_devolucao_prevista DATE NOT NULL,
    data_devolucao_real DATE,
    status ENUM('ativo','atrasado','devolvido') DEFAULT 'ativo',
    FOREIGN KEY (id_usuario) REFERENCES usuario(id),
    FOREIGN KEY (id_acervo) REFERENCES acervo(id)
);


CREATE TABLE IF NOT EXISTS reserva (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_acervo INT NOT NULL,
    data_reserva DATE NOT NULL DEFAULT (CURDATE()),
    status ENUM('ativa','concluida','cancelada') DEFAULT 'ativa',
    FOREIGN KEY (id_usuario) REFERENCES usuario(id),
    FOREIGN KEY (id_acervo)  REFERENCES acervo(id)
);


CREATE TABLE IF NOT EXISTS multa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_emprestimo INT NOT NULL UNIQUE,
    valor DECIMAL(8,2) NOT NULL,
    status ENUM('pendente','pago') DEFAULT 'pendente',
    data_pagamento DATE,
    FOREIGN KEY (id_emprestimo) REFERENCES emprestimo(id)
);