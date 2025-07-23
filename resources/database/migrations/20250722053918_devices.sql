-- migrate:up
CREATE TABLE devices (
    id UUID NOT NULL,
    user_id UUID NOT NULL,
    device_type VARCHAR(50) NOT NULL,
    device_token VARCHAR(255) NOT NULL UNIQUE,
    last_logged_in_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- migrate:down
DROP TABLE IF EXISTS devices;
