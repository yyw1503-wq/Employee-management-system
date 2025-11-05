-- Delete old table(if exist)
DROP TABLE IF EXISTS sample_data;

-- Create employees table
CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    employee_id VARCHAR(20) UNIQUE NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    department VARCHAR(100),
    position VARCHAR(100),
    salary DECIMAL(10, 2),
    hire_date DATE,
    country VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create index to speed up queries
CREATE INDEX idx_employee_id ON employees(employee_id);
CREATE INDEX idx_department ON employees(department);
CREATE INDEX idx_hire_date ON employees(hire_date);

-- Insert some testing data
INSERT INTO employees (employee_id, first_name, last_name, email, department, position, salary, hire_date, country) VALUES 
    ('EMP001', 'John', 'Doe', 'john.doe@company.com', 'Engineering', 'Software Engineer', 85000.00, '2020-01-15', 'United States'),
    ('EMP002', 'Jane', 'Smith', 'jane.smith@company.com', 'Marketing', 'Marketing Manager', 75000.00, '2019-06-20', 'Canada'),
    ('EMP003', 'Mike', 'Johnson', 'mike.j@company.com', 'Sales', 'Sales Representative', 65000.00, '2021-03-10', 'United Kingdom');
