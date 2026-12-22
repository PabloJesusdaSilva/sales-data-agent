CREATE TABLE regions (
    cd_region INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nm_region TEXT NOT NULL UNIQUE
);

CREATE TABLE customers (
    cd_customer INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nm_customer TEXT NOT NULL,
    cd_region INTEGER NOT NULL REFERENCES regions(cd_region),
    ds_segment TEXT NOT NULL 
);

CREATE TABLE products (
    cd_product INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nm_product TEXT NOT NULL UNIQUE,
    ds_category TEXT NOT NULL,
    vl_price NUMERIC(10, 2) NOT NULL CHECK (vl_price >= 0)
);

CREATE TABLE orders (
    cd_order INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cd_customer INTEGER NOT NULL REFERENCES customers(cd_customer),
    dt_order DATE NOT NULL, 
    ds_status TEXT NOT NULL CHECK (ds_status in ('aberto', 'faturado', 'cancelado'))
);

CREATE TABLE order_items (
    cd_order_item INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cd_order INTEGER NOT NULL REFERENCES orders(cd_order),
    cd_product INTEGER NOT NULL REFERENCES products(cd_product),
    qt_quantity INTEGER NOT NULL CHECK (qt_quantity > 0),
    vl_unit_price NUMERIC(10, 2) NOT NULL CHECK (vl_unit_price >= 0)
);