import os

import pyodbc
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    conn_str = os.environ.get("AZURE_SQL_CONNECTION_STRING")
    if not conn_str:
        raise SystemExit("AZURE_SQL_CONNECTION_STRING is missing in .env")

    cn = pyodbc.connect(conn_str)
    cur = cn.cursor()
    cur.execute("SELECT TOP 5 * FROM Portal.[User]")
    rows = cur.fetchall()
    print("Connection OK. Rows from Portal.[User]:")
    for row in rows:
        print(row)
    cur.close()
    cn.close()


if __name__ == "__main__":
    main()
