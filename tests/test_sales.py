import pytest
import psycopg

from src.db.connection import get_reader_connection
from src.tools.sales import (
    get_revenue_by_region,
    get_revenue_by_product,
    get_revenue_by_month,
    _validate_period,
)


@pytest.fixture
def conn():
    with get_reader_connection() as connection:
        yield connection

def test_reader_cannot_delete(conn):
    with pytest.raises(psycopg.errors.InsufficientPrivilege):
        conn.execute("DELETE FROM order_items WHERE 1=0")

def test_reader_query_times_out(conn):
    with pytest.raises(psycopg.errors.QueryCanceled):
        conn.execute("SELECT pg_sleep(10)")

def test_region_returns_empty_list_without_sales(conn):
    result = get_revenue_by_region(conn, "2025-01-01", "2025-01-31")

    assert result == {"status": "success", "data": []}


def test_region_and_product_totals_match(conn):
    regions = get_revenue_by_region(conn, "2026-07-01", "2026-12-23")
    products = get_revenue_by_product(conn, "2026-07-01", "2026-12-23")
    region_total = sum(item["revenue"] for item in regions["data"])
    product_total = sum(item["revenue"] for item in products["data"])

    assert region_total > 0
    assert region_total == product_total


def test_month_and_regions_totals_match(conn):
    months = get_revenue_by_month(conn, "2026-07-01", "2026-12-23")
    regions = get_revenue_by_region(conn, "2026-07-01", "2026-12-23")
    month_total = sum(item["revenue"] for item in months["data"])
    region_total = sum(item["revenue"] for item in regions["data"])

    assert month_total == region_total
    assert region_total > 0


def test_region_returns_error_for_invalid_date(conn):
    result = get_revenue_by_region(conn, "2026-02-30", "2026-12-23")
    assert result["status"] == "error"


def test_month_returns_error_for_invalid_date(conn):
    result = get_revenue_by_month(conn, "2026-02-30", "2026-12-23")
    assert result["status"] == "error"


def test_region_return_error_for_inverted_period(conn):
    result = get_revenue_by_region(conn, "2026-12-23", "2026-07-01")
    assert result["status"] == "error"
