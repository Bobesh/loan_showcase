CREATE TABLE IF NOT EXISTS loan_applications (
                                                 id SERIAL PRIMARY KEY,
                                                 first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(150),
    loan_eur NUMERIC,
    due_time TIMESTAMP,
    purpose VARCHAR(255),
    former_prisoner BOOLEAN,
    credit INT,
    created_at TIMESTAMP DEFAULT NOW(),
    status VARCHAR(50)
    );

CREATE TABLE IF NOT EXISTS loan_incomes (
                                            id SERIAL PRIMARY KEY,
                                            application_id INT REFERENCES loan_applications(id),
    year INT,
    income_eur NUMERIC
    );
