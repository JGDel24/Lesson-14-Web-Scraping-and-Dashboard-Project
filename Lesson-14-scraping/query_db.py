import sqlite3
import pandas as pd
import argparse
import os

DB_FILE = "mlb_history.db"

EXAMPLES = """
EXAMPLES:
- List all tables:
    python query_db.py --list
- Run a custom SQL:
    python query_db.py --sql "SELECT Year, Event FROM mlb_history WHERE Year >= 2000"
- Example join (if you have two tables):
    python query_db.py --sql "SELECT a.Year, a.Event, b.some_col FROM table_a a JOIN table_b b ON ..."
"""

def list_tables(conn):
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [r[0] for r in cur.fetchall()]
    return tables

def run_query(conn, sql):
    df = pd.read_sql(sql, conn)
    return df

def main():
    parser = argparse.ArgumentParser(description="Query mlb_history.db", epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--list", action="store_true", help="List tables in the DB")
    parser.add_argument("--sql", type=str, help="SQL to run (use quotes)")
    parser.add_argument("--out", type=str, help="Optional CSV path to save results")
    args = parser.parse_args()

    if not os.path.exists(DB_FILE):
        print(f"[!] DB file {DB_FILE} not found. Run import_db.py first.")
        return

    conn = sqlite3.connect(DB_FILE)
    if args.list:
        tables = list_tables(conn)
        print("Tables in DB:")
        for t in tables:
            print(" -", t)
        conn.close()
        return

    if args.sql:
        try:
            df = run_query(conn, args.sql)
            print(df.to_string(index=False))
            if args.out:
                df.to_csv(args.out, index=False)
                print("[+] Saved results to", args.out)
        except Exception as ex:
            print("Query Error:", ex)
    else:
        # interactive prompt if no args
        print("Enter SQL (single line) or 'quit' to exit. Type --list to show tables.")
        while True:
            s = input("sql> ").strip()
            if s.lower() in ("quit", "exit"):
                break
            if s == "--list":
                print("\n".join(list_tables(conn)))
                continue
            if not s:
                continue
            try:
                df = run_query(conn, s)
                print(df.to_string(index=False))
            except Exception as ex:
                print("Query error:", ex)
    conn.close()

if __name__ == "__main__":
    main()
