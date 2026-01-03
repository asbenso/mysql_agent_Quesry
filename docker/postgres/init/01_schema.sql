-- Employees demo schema

CREATE TABLE departments (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE employees (
  id SERIAL PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name  TEXT NOT NULL,
  email      TEXT NOT NULL UNIQUE,
  job_title  TEXT NOT NULL,
  salary     NUMERIC(12,2) NOT NULL CHECK (salary >= 0),
  hire_date  DATE NOT NULL,
  department_id INT NOT NULL REFERENCES departments(id)
);

CREATE INDEX idx_employees_department_id ON employees(department_id);
CREATE INDEX idx_employees_hire_date ON employees(hire_date);
CREATE INDEX idx_employees_last_name ON employees(last_name);
