CREATE ROLE sales_reader LOGIN PASSWORD :'reader_password';

GRANT CONNECT ON DATABASE sales_data TO sales_reader;
GRANT USAGE ON SCHEMA public to sales_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO sales_reader;
ALTER ROLE sales_reader SET statement_timeout = '5'