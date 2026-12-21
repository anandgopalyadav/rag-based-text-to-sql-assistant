
import sqlglot
from sqlglot import exp
import config


def validate_sql(query):

    if not query or not query.strip():
        return False, "SQL query is empty."

    try:
        dialect = (
            "postgres"
            if config.DB_TYPE == "postgres"
            else "mysql"
        )

        statements = sqlglot.parse(
            query,
            read=dialect
        )

        statements = [
            statement
            for statement in statements
            if statement is not None
        ]

        if len(statements) == 0:
            return False, "No valid SQL statement found."

        if len(statements) > 1:
            return False, "Only one SQL statement is allowed at a time."

        parsed_query = statements[0]

        if isinstance(parsed_query, exp.Select):
            if not parsed_query.expressions:
                return False, "SELECT must contain a column or expression."

        return True, "SQL query is valid."

    except sqlglot.errors.ParseError:
        return False, "Invalid SQL syntax."

    except Exception as error:
        return False, f"SQL validation failed: {str(error)}"
