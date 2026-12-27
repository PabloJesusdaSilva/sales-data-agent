from os import name
import psycopg

def get_revenue_by_region(conn: psycopg.Connection, start_date: str, end_date: str) -> dict:
    sql = """
    SELECT 
          r.nm_region
        , SUM(i.qt_quantity * i.vl_unit_price) AS vl_revenue
    FROM order_items i
    JOIN orders o ON o.cd_order = i.cd_order
    JOIN customers c ON c.cd_customer = o.cd_customer
    JOIN regions r ON r.cd_region = c.cd_region
    WHERE 1=1
          AND o.ds_status = 'faturado'
          AND o.dt_order BETWEEN %s AND %s
    GROUP BY r.nm_region
    ORDER BY vl_revenue DESC
    """

    rows = conn.execute(sql, (start_date, end_date)).fetchall()
    data = [{"region": region, "revenue": revenue} for region, revenue in rows]
    return {"status": "success", "data": data}