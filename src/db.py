import os
import mysql.connector
from mysql.connector import Error

DB_CONFIG = {
    "host":     os.getenv("DB_HOST",   "localhost"),
    "port":     int(os.getenv("DB_PORT", "3306")),
    "user":     os.getenv("DB_USER",   "root"),
    "password": os.getenv("DB_PASS",   "root"),
    "database": os.getenv("DB_NAME",   "biblioteca_unb"),
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def run_query(sql: str, params=None, fetch=False):
    """Executa qualquer SQL. fetch=True retorna linhas."""
    conn = get_connection()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params or ())
        if fetch:
            return cur.fetchall()
        conn.commit()
        return cur.lastrowid
    except Error as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

# ── Usuários ──────────────────────────────────────────────────
def get_usuarios():
    return run_query(
        "SELECT id, nome, email, telefone, tipo FROM usuario ORDER BY nome",
        fetch=True
    )

def insert_usuario(nome, email, telefone, tipo, foto_bytes=None):
    return run_query(
        "INSERT INTO usuario (nome, email, telefone, tipo, foto) VALUES (%s,%s,%s,%s,%s)",
        (nome, email, telefone, tipo, foto_bytes)
    )

def update_usuario(id_, nome, email, telefone, tipo):
    run_query(
        "UPDATE usuario SET nome=%s, email=%s, telefone=%s, tipo=%s WHERE id=%s",
        (nome, email, telefone, tipo, id_)
    )

def delete_usuario(id_):
    emprestimos = run_query(
        "SELECT COUNT(*) AS n FROM emprestimo WHERE id_usuario=%s",
        (id_,), fetch=True
    )
    if emprestimos[0]["n"] > 0:
        raise ValueError("Usuário possui histórico de empréstimos e não pode ser excluído.")
    reservas = run_query(
        "SELECT COUNT(*) AS n FROM reserva WHERE id_usuario=%s",
        (id_,), fetch=True
    )
    if reservas[0]["n"] > 0:
        raise ValueError("Usuário possui histórico de reservas e não pode ser excluído.")
    run_query("DELETE FROM usuario WHERE id=%s", (id_,))

def get_foto_usuario(id_):
    rows = run_query("SELECT foto FROM usuario WHERE id=%s", (id_,), fetch=True)
    return rows[0]["foto"] if rows else None

# ── Acervo ──────────────────────────────────────────────────
def get_acervo():
    return run_query(
        """SELECT a.id, a.titulo, a.ano, a.tipo, a.isbn, a.id_editora,
                  e.nome AS editora, a.disponivel
           FROM acervo a
           LEFT JOIN editora e ON a.id_editora = e.id
           ORDER BY a.titulo""",
        fetch=True
    )

def insert_acervo(titulo, ano, tipo, isbn, id_editora):
    return run_query(
        "INSERT INTO acervo (titulo, ano, tipo, isbn, id_editora) VALUES (%s,%s,%s,%s,%s)",
        (titulo, ano, tipo, isbn, id_editora)
    )

def update_acervo(id_, titulo, ano, tipo, isbn, id_editora):
    run_query(
        "UPDATE acervo SET titulo=%s, ano=%s, tipo=%s, isbn=%s, id_editora=%s WHERE id=%s",
        (titulo, ano, tipo, isbn, id_editora, id_)
    )

def delete_acervo(id_):
    emprestimos = run_query(
        "SELECT COUNT(*) AS n FROM emprestimo WHERE id_acervo=%s",
        (id_,), fetch=True
    )
    if emprestimos[0]["n"] > 0:
        raise ValueError("Obra possui histórico de empréstimos e não pode ser excluída.")
    reservas = run_query(
        "SELECT COUNT(*) AS n FROM reserva WHERE id_acervo=%s",
        (id_,), fetch=True
    )
    if reservas[0]["n"] > 0:
        raise ValueError("Obra possui histórico de reservas e não pode ser excluída.")
    run_query("DELETE FROM acervo WHERE id=%s", (id_,))

def get_acervo_disponiveis():
    return run_query(
        "SELECT id, titulo FROM acervo WHERE disponivel=1 ORDER BY titulo",
        fetch=True
    )

# ── Autores ──────────────────────────────────────────────────
def get_autores():
    return run_query("SELECT * FROM autor ORDER BY nome", fetch=True)

def insert_autor(nome, data_nasc=None):
    return run_query(
        "INSERT INTO autor (nome, data_nasc) VALUES (%s,%s)",
        (nome, data_nasc or None)
    )

def delete_autor(id_):
    run_query("DELETE FROM autor WHERE id=%s", (id_,))

# ── Categorias ──────────────────────────────────────────────
def get_categorias():
    return run_query("SELECT * FROM categoria ORDER BY nome", fetch=True)

def insert_categoria(nome):
    return run_query("INSERT INTO categoria (nome) VALUES (%s)", (nome,))

def delete_categoria(id_):
    run_query("DELETE FROM categoria WHERE id=%s", (id_,))

# ── Editoras ──────────────────────────────────────────────────
def get_editoras():
    return run_query("SELECT * FROM editora ORDER BY nome", fetch=True)

def insert_editora(nome, cidade, pais="Brasil"):
    return run_query(
        "INSERT INTO editora (nome, cidade, pais) VALUES (%s,%s,%s)",
        (nome, cidade, pais)
    )

def delete_editora(id_):
    run_query("DELETE FROM editora WHERE id=%s", (id_,))

# ── Empréstimos ──────────────────────────────────────────────
def get_emprestimos_ativos():
    return run_query("SELECT * FROM vw_emprestimos_ativos", fetch=True)

def insert_emprestimo(id_usuario, id_acervo):
    acervo = run_query(
        "SELECT disponivel FROM acervo WHERE id=%s", (id_acervo,), fetch=True
    )
    if not acervo:
        raise ValueError("Obra não encontrada.")
    if acervo[0]["disponivel"] == 0:
        raise ValueError("Obra não disponível para empréstimo.")

    reserva = run_query(
        """SELECT id_usuario FROM reserva
           WHERE id_acervo=%s AND status='ativa'
           ORDER BY data_reserva ASC
           LIMIT 1""",
        (id_acervo,), fetch=True
    )
    if reserva and reserva[0]["id_usuario"] != id_usuario:
        raise ValueError("Esta obra está reservada para outro usuário.")

    ja_tem = run_query(
        "SELECT COUNT(*) AS n FROM emprestimo WHERE id_usuario=%s AND id_acervo=%s AND status IN ('ativo','atrasado')",
        (id_usuario, id_acervo), fetch=True
    )
    if ja_tem[0]["n"] > 0:
        raise ValueError("Usuário já possui esta obra emprestada.")

    return run_query(
        """INSERT INTO emprestimo (id_usuario, id_acervo, data_emprestimo, data_devolucao_prevista)
           VALUES (%s, %s, CURDATE(), DATE_ADD(CURDATE(), INTERVAL 7 DAY))""",
        (id_usuario, id_acervo)
    )

def devolver_livro(id_emprestimo):
    run_query("CALL sp_devolver_livro(%s)", (id_emprestimo,))

def delete_emprestimo(id_):
    row = run_query(
        "SELECT id_acervo, status FROM emprestimo WHERE id=%s",
        (id_,), fetch=True
    )
    if row and row[0]["status"] in ("ativo", "atrasado"):
        run_query(
            "UPDATE acervo SET disponivel=1 WHERE id=%s",
            (row[0]["id_acervo"],)
        )
    run_query("DELETE FROM multa WHERE id_emprestimo=%s", (id_,))
    run_query("DELETE FROM emprestimo WHERE id=%s", (id_,))

def get_todos_emprestimos():
    return run_query(
        """SELECT e.id, u.nome AS usuario, a.titulo AS obra,
                  e.data_emprestimo, e.data_devolucao_prevista,
                  e.data_devolucao_real, e.status
           FROM emprestimo e
           JOIN usuario u ON e.id_usuario = u.id
           JOIN acervo  a ON e.id_acervo  = a.id
           ORDER BY e.id DESC""",
        fetch=True
    )

# ── Reservas ──────────────────────────────────────────────────
def get_reservas_ativas():
    return run_query(
        """SELECT r.id, u.nome AS usuario, a.titulo AS obra,
                  r.data_reserva, r.status
           FROM reserva r
           JOIN usuario u ON r.id_usuario = u.id
           JOIN acervo  a ON r.id_acervo  = a.id
           WHERE r.status = 'ativa'
           ORDER BY r.data_reserva""",
        fetch=True
    )

def get_todas_reservas():
    return run_query(
        """SELECT r.id, u.nome AS usuario, a.titulo AS obra,
                  r.data_reserva, r.status
           FROM reserva r
           JOIN usuario u ON r.id_usuario = u.id
           JOIN acervo  a ON r.id_acervo  = a.id
           ORDER BY r.id DESC""",
        fetch=True
    )

def insert_reserva(id_usuario, id_acervo):
    acervo = run_query(
        "SELECT disponivel FROM acervo WHERE id=%s", (id_acervo,), fetch=True
    )
    if not acervo:
        raise ValueError("Obra não encontrada.")
    if acervo[0]["disponivel"] == 1:
        raise ValueError("A obra está disponível. Não é possível reservar, apenas emprestar.")
    existente = run_query(
        "SELECT COUNT(*) AS n FROM reserva WHERE id_acervo=%s AND status='ativa'",
        (id_acervo,), fetch=True
    )
    if existente[0]["n"] > 0:
        raise ValueError("Já existe uma reserva ativa para esta obra.")
    return run_query(
        "INSERT INTO reserva (id_usuario, id_acervo, data_reserva) VALUES (%s,%s,CURDATE())",
        (id_usuario, id_acervo)
    )

def cancelar_reserva(id_reserva):
    run_query(
        "UPDATE reserva SET status='cancelada' WHERE id=%s", (id_reserva,)
    )

# ── Multas ──────────────────────────────────────────────────
def get_multas_pendentes():
    return run_query("SELECT * FROM vw_multas_pendentes", fetch=True)

def get_todas_multas():
    return run_query(
        """SELECT m.id AS multa_id, u.nome AS usuario, a.titulo AS obra,
                  m.valor, m.status, m.data_pagamento
           FROM multa m
           JOIN emprestimo e ON m.id_emprestimo = e.id
           JOIN usuario    u ON e.id_usuario    = u.id
           JOIN acervo     a ON e.id_acervo     = a.id
           ORDER BY m.id DESC""",
        fetch=True
    )

def pagar_multa(id_multa):
    run_query("CALL sp_pagar_multa(%s)", (id_multa,))

# ── Dashboard ──────────────────────────────────────────────────
def get_dashboard():
    total_usuarios   = run_query("SELECT COUNT(*) AS n FROM usuario",   fetch=True)[0]["n"]
    total_obras      = run_query("SELECT COUNT(*) AS n FROM acervo",    fetch=True)[0]["n"]
    emprestimos_ativ = run_query(
        "SELECT COUNT(*) AS n FROM emprestimo WHERE status IN ('ativo','atrasado')",
        fetch=True
    )[0]["n"]
    multas_pend = run_query(
        "SELECT COUNT(*) AS n FROM multa WHERE status='pendente'",
        fetch=True
    )[0]["n"]
    return {
        "Usuários":            total_usuarios,
        "Obras no Acervo":     total_obras,
        "Empréstimos Ativos":  emprestimos_ativ,
        "Multas Pendentes":    multas_pend,
    }