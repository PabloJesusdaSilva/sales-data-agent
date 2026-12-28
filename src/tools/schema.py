import psycopg


def list_tables(conn: psycopg.Connection) -> dict:
    sql = "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name;"
    rows = conn.execute(sql).fetchall()
    tables = [row[0] for row in rows]

    return {"status": "success", "data": tables}
