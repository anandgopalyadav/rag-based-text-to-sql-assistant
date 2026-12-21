
from utils.query_explainer import explain_sql_query

user_question = "Show employees earning more than 50000."

query = """
SELECT employee_name, salary
FROM employees
WHERE salary > 50000;
"""

try:
    explanation = explain_sql_query(user_question, query)

    print("\nUser Question:")
    print(user_question)

    print("\nSQL Query:")
    print(query)

    print("\nSQL Explanation:")
    print(explanation)

except Exception as e:
    print("Error:", e)


