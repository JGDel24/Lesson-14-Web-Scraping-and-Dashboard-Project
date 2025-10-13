import pandas as pd
import sqlite3
import os
import re

DATA_DIR = "data"
DB_FILE = "mlb_history.db"

def safe_table_name(filename):
    name = os.path.splitext(os.path.basename(filename))[0]
    # keep alphanum + underscore
    name = re.sub(r'\W+', '_', name)
    return name.lower()

def convert_dtypes(df):
    # Try to convert Year to int
    if 'Year' in df.columns:
        df['Year'] = df['Year'].replace({'N/A': None, '': None})
        try:
            df['Year'] = pd.to_numeric(df['Year'], errors='coerce').astype('Int64')
        except Exception:
            pass
    # Additional conversions can go here
    return df

def import_all_csvs(data_dir=DATA_DIR, db_file=DB_FILE):
    csvs = [os.path.join(data_dir, f) for f in os.listdir(data_dir) if f.endswith('.csv')]
    if not csvs:
        print("[!] No CSV files found in", data_dir)
        return

    conn = sqlite3.connect(db_file)
    for csv in csvs:
        try:
            print("[+] Importing", csv)
            df = pd.read_csv(csv)
            df = convert_dtypes(df)
            tbl = safe_table_name(csv)
            df.to_sql(tbl, conn, if_exists='replace', index=False)
            print(f"    -> Imported into table: {tbl} ({len(df)} rows)")
        except Exception as ex:
            print("Error importing", csv, ":", ex)
    conn.close()
    print("[+] Done. DB written to", db_file)

if __name__ == "__main__":
    import_all_csvs()
