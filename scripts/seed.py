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

def seed_customers(conn) -> None:
    rows = conn.execute("SELECT nm_region, cd_region from regions").fetchall()
    region_ids = dict(rows)

    customers = [
        ("Mercado Central",                 "Sudeste",          "varejo"),
        ("Supermercado Bom Preço",          "Sudeste",          "varejo"),
        ("Distribuidora Paulista",          "Sudeste",          "atacado"),
        ("Padaria Pão Dourado",             "Sul",              "food service"),
        ("Atacadão do Sul",                 "Sul",              "atacado"),
        ("Empório Cerrado",                 "Centro-Oeste",     "varejo"),
        ("Restaurante Sabor do Campo",      "Centro-Oeste",     "food service"),
        ("Mercadinho Amazônia",             "Norte",            "varejo"),
        ("Cafeteria Beira-Mar",             "Nordeste",         "food service"),
        ("Distribuidora Nordeste Forte",    "Nordeste",         "atacado"),
    ]
    sql = "INSERT INTO customers(nm_customer, cd_region, ds_segment) VALUES(%s, %s, %s)"

    for name, region, segment in customers:
        conn.execute(
            sql,
            (name, region_ids[region], segment)
        )

if __name__ == "__main__":
    with get_connection() as conn:
        reset_tables(conn)
        seed_regions(conn)
        seed_customers(conn)