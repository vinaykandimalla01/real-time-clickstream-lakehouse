CREATE TABLE IF NOT EXISTS orders (

    order_id VARCHAR(50) PRIMARY KEY,

    user_id VARCHAR(50),

    product_id VARCHAR(50),

    quantity INTEGER,

    unit_price NUMERIC(10,2),

    order_amount NUMERIC(10,2),

    payment_method VARCHAR(50),

    order_status VARCHAR(50),

    order_timestamp TIMESTAMP
);