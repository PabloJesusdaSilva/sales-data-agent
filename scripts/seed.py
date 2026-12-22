from src.db.connection import get_connection

def reset_tables(conn) -> None:
    sql = "TRUNCATE order_items, orders, customers, products, regions RESTART IDENTITY CASCADE;"
    conn.execute(sql)

def seed_regions(conn) -> None:
    regions = ["Sudeste", "Sul", "Centro-Oeste", "Norte", "Nordeste"]
    sql = "INSERT INTO regions (nm_region) VALUES (%s)"

    for name in regions:
        conn.execute(
            sql, 
            (name, ),
        )

if __name__ == "__main__":
    with get_connection() as conn:
        reset_tables(conn)
        seed_regions(conn)