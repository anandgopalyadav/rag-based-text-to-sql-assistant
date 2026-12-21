
from validation.sql_validator import validate_sql

test_cases = [
    ("SELECT", "SELECT * FROM employees;", True),
    ("INSERT", "INSERT INTO employees (employee_id, employee_name) VALUES (10, 'Rahul');", True),
    ("UPDATE", "UPDATE employees SET salary = 60000 WHERE employee_id = 10;", True),
    ("DELETE", "DELETE FROM employees WHERE employee_id = 10;", True),
    ("CREATE", "CREATE TABLE test_table (id INT PRIMARY KEY);", True),
    ("ALTER", "ALTER TABLE employees ADD COLUMN age INT;", True),
    ("DROP", "DROP TABLE test_table;", True),
    ("Multiple statements", "SELECT * FROM employees; DROP TABLE employees;", False),
    ("Invalid SELECT", "SELECT FROM employees;", False),
    ("Empty query", "", False)
]

for name, query, expected in test_cases:
    is_valid, message = validate_sql(query)

    result = "PASS" if is_valid == expected else "FAIL"

    print("-" * 50)
    print(f"Test: {name}")
    print(f"Expected: {expected}")
    print(f"Actual: {is_valid}")
    print(f"Result: {result}")
    print(f"Message: {message}")

print("\nAll tests completed.")
