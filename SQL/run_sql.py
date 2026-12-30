"""
Load the clean CSV files into a small SQLite database, run every query in
02_analysis_queries.sql and save the answers in sql_results.md.

How to run (from the SQL folder):
    pip install pandas
    python run_sql.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

SQL_FOLDER = Path(__file__).parent
CLEAN_FOLDER = SQL_FOLDER.parent / "Clean_Data"

# table name in the database -> CSV file
TABLES = {
    "state_quarter": "phonepe_state_quarter_clean.csv",
    "district_quarter": "phonepe_district_quarter_clean.csv",
    "payment_type": "phonepe_payment_type_clean.csv",
}


def create_database(connection):
    """Create the tables and fill them with the clean data."""
    create_script = (SQL_FOLDER / "01_create_tables.sql").read_text(encoding="utf-8")
    connection.executescript(create_script)

    for table_name, file_name in TABLES.items():
        table = pd.read_csv(CLEAN_FOLDER / file_name)
        table.to_sql(table_name, connection, if_exists="append", index=False)
        print(table_name, ":", len(table), "rows")


def read_queries():
    """Return a list of (question, query) from the SQL file."""
    text = (SQL_FOLDER / "02_analysis_queries.sql").read_text(encoding="utf-8")
    queries = []
    for part in text.split(";"):
        question = ""
        sql_lines = []
        for line in part.splitlines():
            if line.startswith("-- Q"):
                question = line.replace("-- ", "", 1)
            elif not line.startswith("--"):
                sql_lines.append(line)
        query = "\n".join(sql_lines).strip()
        if query != "":
            queries.append((question, query))
    return queries


def make_markdown_table(table):
    """Change a pandas table into a Markdown table."""
    lines = []
    lines.append("| " + " | ".join(table.columns) + " |")
    lines.append("|" + "---|" * len(table.columns))
    for row in table.itertuples(index=False):
        cells = []
        for value in row:
            if pd.isna(value):
                cells.append("")
            elif isinstance(value, float) and value.is_integer():
                cells.append(str(int(value)))
            else:
                cells.append(str(value))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main():
    connection = sqlite3.connect(":memory:")   # the database lives only in memory
    create_database(connection)

    page = ["# SQL results", "",
            "This page is made by `run_sql.py`. The queries are in "
            "[02_analysis_queries.sql](02_analysis_queries.sql).", ""]

    for question, query in read_queries():
        result = pd.read_sql_query(query, connection)
        page.append("## " + question)
        page.append("")
        page.append(make_markdown_table(result))
        page.append("")
        print("Done:", question)

    connection.close()
    (SQL_FOLDER / "sql_results.md").write_text("\n".join(page), encoding="utf-8")
    print("Saved sql_results.md")


if __name__ == "__main__":
    main()
