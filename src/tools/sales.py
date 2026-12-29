import psycopg

from datetime import date


def _validate_period(start_date: str, end_date: str) -> str | None:
    try:
        start = date.fromisoformat(start_date)
        end = date.fromisoformat(end_date)
    except ValueError:
        return "Invalid date. Use a real date in YYYY-MM-DD format."

    if start > end:
        return "The start date is later than the end date."

    return None


def get_revenue_by_region(
    conn: psycopg.Connection, start_date: str, end_date: str
) -> dict:
    error = _validate_period(start_date, end_date)
    if error:
        return {"status": "error", "message": error}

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


def get_revenue_by_product(
    conn: psycopg.Connection, start_date: str, end_date: str
) -> dict:
    error = _validate_period(start_date, end_date)
    if error:
        return {"status": "error", "message": error}

    sql = """
      SELECT
            p.nm_product
            , SUM(i.qt_quantity) AS qt_sold
            , SUM(i.qt_quantity * i.vl_unit_price) AS vl_revenue
      FROM order_items i
      JOIN orders o ON o.cd_order = i.cd_order
      JOIN products p ON p.cd_product = i.cd_product
      WHERE 1=1
            AND o.ds_status = 'faturado'
            AND o.dt_order BETWEEN %s AND %s
      GROUP BY p.nm_product
      ORDER BY vl_revenue DESC
      """

    rows = conn.execute(sql, (start_date, end_date)).fetchall()
    data = [
        {"product": product, "quantity": quantity, "revenue": revenue}
        for product, quantity, revenue in rows
    ]
    return {"status": "success", "data": data}


def get_revenue_by_month(
    conn: psycopg.Connection, start_date: str, end_date: str
) -> dict:
    error = _validate_period(start_date, end_date)
    if error:
        return {"status": "error", "message": error}

    sql = """
      SELECT
              TO_CHAR(o.dt_order, 'YYYY-MM') AS ds_month
            , COUNT(DISTINCT o.cd_order) AS qt_orders
            , SUM(i.qt_quantity * i.vl_unit_price) AS vl_revenue
      FROM order_items i
      JOIN orders o ON o.cd_order = i.cd_order
      WHERE 1=1
            AND o.ds_status = 'faturado'
            AND o.dt_order BETWEEN %s AND %s
      GROUP BY ds_month
      ORDER BY ds_month
      """

    rows = conn.execute(sql, (start_date, end_date)).fetchall()
    data = [
        {"month": month, "orders": orders, "revenue": revenue}
        for month, orders, revenue in rows
    ]
    return {"status": "success", "data": data}
