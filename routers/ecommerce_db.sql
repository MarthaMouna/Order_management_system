CREATE DATABASE ecommerce_db;

USE ecommerce_db;

CREATE TABLE products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100),
    price FLOAT,
    stock INT
);

CREATE TABLE orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    product_id INT,
    quantity INT,
    total_price FLOAT,
    FOREIGN KEY(product_id) REFERENCES products(id)
);