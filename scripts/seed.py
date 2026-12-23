import random

from decimal import Decimal
from datetime import date, timedelta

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

def seed_products(conn) -> None:
    products = [
        ("Café Tradicional 500g",   "café",         Decimal("18.90")),
        ("Café Extraforte 500g",    "café",         Decimal("19.90")),
        ("Café em Grãos 1kg",       "café",         Decimal("54.90")),
        ("Cápsulas Espresso 10un",  "cápsulas",     Decimal("21.50")),
        ("Cappuccino 200g",         "solúveis",     Decimal("16.90")),
        ("Achocolatado 400g",       "solúveis",     Decimal("9.90")),
        ("Filtro de Papel 103",     "acessórios",   Decimal("6.50")),
        ("Refresco em Pó 25g",      "refrescos",    Decimal("1.50")),
    ]

    sql = "INSERT INTO products(nm_product, ds_category, vl_price) VALUES (%s, %s, %s)"
    for name, category, price in products:
        conn.execute(
            sql,
            (name, category, price)
        )

def seed_orders(conn) -> None:
    rows = conn.execute("SELECT cd_customer FROM customers ORDER BY cd_customer").fetchall()
    customer_ids = [row[0] for row in rows]

    start = date(2026, 7, 1)
    statuses = ["faturado", "aberto", "cancelado"]
    sql = "INSERT INTO orders(cd_customer, dt_order, ds_status) VALUES (%s, %s, %s)"

    for _ in range(200):
        status = random.choices(statuses, weights=[80, 12, 8])[0]
        customer_id = random.choice(customer_ids)
        order_date = start + timedelta(days=random.randint(0, 175))
        conn.execute(
            sql,
            (customer_id, order_date, status)
        )

def seed_order_items(conn) -> None:
    order_rows = conn.execute("SELECT cd_order FROM orders ORDER BY cd_order").fetchall()
    order_ids = [row[0] for row in order_rows]

    products = conn.execute(
        "SELECT cd_product, vl_price FROM products ORDER BY cd_product"
    ).fetchall()

    sql = "INSERT INTO order_items(cd_order, cd_product, qt_quantity, vl_unit_price) VALUES(%s, %s, %s, %s)"

    for order_id in order_ids:
        chosen = random.sample(products, k=random.randint(1, 4))
        for product_id, price in chosen:
            quantity = random.randint(1, 20)
            conn.execute(
                sql,
                (order_id, product_id, quantity, price)
            )

if __name__ == "__main__":
    random.seed(42)
    with get_connection() as conn:
        reset_tables(conn)
        seed_regions(conn)
        seed_customers(conn)
        seed_products(conn)
        seed_orders(conn)
        seed_order_items(conn)