INSERT INTO departments (name) VALUES
  ('Engineering'),
  ('Sales'),
  ('HR'),
  ('Finance'),
  ('Support');

INSERT INTO employees (first_name, last_name, email, job_title, salary, hire_date, department_id) VALUES
  ('Ava',     'Nguyen',  'ava.nguyen@company.com',   'Software Engineer', 125000, '2022-03-14', 1),
  ('Noah',    'Patel',   'noah.patel@company.com',   'Senior Engineer',   155000, '2020-07-06', 1),
  ('Sophia',  'Lopez',   'sophia.lopez@company.com', 'Sales Manager',      98000, '2021-10-18', 2),
  ('Liam',    'Chen',    'liam.chen@company.com',    'Account Executive',  88000, '2023-01-09', 2),
  ('Mia',     'Johnson', 'mia.johnson@company.com',  'HR Generalist',      72000, '2019-05-20', 3),
  ('Ethan',   'Brown',   'ethan.brown@company.com',  'Financial Analyst',  86000, '2022-11-01', 4),
  ('Olivia',  'Davis',   'olivia.davis@company.com', 'Support Lead',       78000, '2020-02-24', 5),
  ('James',   'Wilson',  'james.wilson@company.com', 'Support Engineer',   69000, '2024-06-03', 5);
