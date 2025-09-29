import sqlite3
import json

def create_database():
    conn = sqlite3.connect("countries.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS countries (
            id TEXT PRIMARY KEY,
            iso2Code TEXT,
            name TEXT NOT NULL,
            region TEXT,
            admin_region TEXT,
            income_level TEXT,
            capital_city TEXT,
            longitude REAL,
            latitude REAL
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_name on countries(name)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_region on countries(region)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_income on countries(income_level)")

    conn.commit()
    conn.close()
    print("DB created successfully")

def load_data_from_json():
    with open('countries.json', 'r') as f:
        countries = json.load(f)

    conn = sqlite3.connect("countries.db")
    cursor = conn.cursor()

    cursor.execute('DELETE from countries')
    print(countries)
    for country in countries:
        cursor.execute("""
            INSERT INTO countries
            (id, iso2Code, name, region, admin_region, income_level, capital_city, longitude, latitude)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            country.get('id', ''),
            country.get('iso2Code', ''),
            country.get('name', ''),
            country.get('region', ''),
            country.get('adminRegion', ''),
            country.get('incomeLevel', ''),
            country.get('capitalCity', ''),
            country.get('longitude', 0) if country.get('longitude') else None,
            country.get('latitude', 0) if country.get('latitude') else None
        )
        )

    conn.commit()
    conn.close()

def main():
    print('Setting Up db')
    create_database()
    load_data_from_json()
    print('DB Setup Complete')

if __name__=='__main__':
    main()