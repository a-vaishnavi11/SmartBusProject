SET FOREIGN_KEY_CHECKS = 0;

-- Drop tables if they exist to start fresh
DROP TABLE IF EXISTS passenger_pass;
DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS traffic_data;
DROP TABLE IF EXISTS passenger_counts;
DROP TABLE IF EXISTS buses;
DROP TABLE IF EXISTS routes;
DROP TABLE IF EXISTS drivers;
DROP TABLE IF EXISTS users;


-- Users table (Admins, Passengers)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('admin', 'passenger') DEFAULT 'passenger',
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Drivers table
CREATE TABLE drivers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    license_number VARCHAR(50) UNIQUE NOT NULL,
    phone VARCHAR(20)
);

-- Routes table
CREATE TABLE routes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    route_name VARCHAR(100) NOT NULL,
    start_point VARCHAR(100) NOT NULL,
    end_point VARCHAR(100) NOT NULL,
    distance_km DECIMAL(5,2)
);

-- Buses table
CREATE TABLE buses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    bus_number VARCHAR(20) NOT NULL UNIQUE,
    capacity INT NOT NULL DEFAULT 50,
    route_id INT,
    driver_id INT,
    status ENUM('active', 'inactive', 'maintenance') DEFAULT 'active',
    current_location_lat DECIMAL(10,8),
    current_location_lng DECIMAL(10,8),
    FOREIGN KEY (route_id) REFERENCES routes(id) ON DELETE SET NULL,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE SET NULL
);

-- Passenger Counts (Historical data for crowd prediction)
CREATE TABLE passenger_counts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    bus_id INT,
    route_id INT,
    record_time DATETIME NOT NULL,
    passenger_count INT NOT NULL,
    day_of_week VARCHAR(10),
    is_peak_hour BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (bus_id) REFERENCES buses(id),
    FOREIGN KEY (route_id) REFERENCES routes(id)
);

-- Traffic Data (Historical data for arrival prediction)
CREATE TABLE traffic_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    route_id INT,
    record_time DATETIME NOT NULL,
    congestion_level INT, -- 1: Low, 2: Medium, 3: High
    average_delay_mins INT,
    FOREIGN KEY (route_id) REFERENCES routes(id)
);

-- Passenger Bus Pass table
CREATE TABLE passenger_pass (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    pass_number VARCHAR(50) UNIQUE NOT NULL,
    valid_from DATE NOT NULL,
    valid_until DATE NOT NULL,
    status ENUM('active', 'expired', 'suspended') DEFAULT 'active',
    qr_code_data VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Predictions (Optional table to store cached predictions)
CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    bus_id INT,
    predicted_arrival_time DATETIME,
    predicted_crowd_level VARCHAR(20),
    prediction_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (bus_id) REFERENCES buses(id)
);

SET FOREIGN_KEY_CHECKS = 1;
