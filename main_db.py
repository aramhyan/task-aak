import sqlite3
from http.client import HTTPException
from os.path import curdir

from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(
    version = '2.0.0',
    title = "World Data Countries API"
)

class Country(BaseModel):
    id: str
    iso2Code: str
    name: str
    region: Optional[str] = None
    admin_region: Optional[str] = None
    capital_city: Optional[str] = None
    income_level: Optional[str] = None
    longitude: Optional[float] = None
    latitude: Optional[float] = None

def get_db_connection():
    conn = sqlite3.connect("countries.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get('/')
async def root():
    return {
        'message': 'World Bank Countries API',
        'version': '2.0.0',
        'database': 'SQLite',
        'endpoints': {
            'all_countries': '/countries',
            'country_by_name': "/countries/{country_name}",
        }

    }

@app.get("/countries", response_model=List[Country])
async def get_all_countries(
        limit: int=Query(100, ge=1, le=1000, description='N countries to return'),
        offset: int = Query(0, ge=0, description='N countries to skip'),
        region: Optional[str] = Query(None, description='Filter by region'),
        income_level: Optional[str] = Query(None, description='Filter by income level')
):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT * From countries WHERE 1=1"
    params = []

    if region:
        query+= " AND region LIKE ?"
        params.append(f'%{region}%')
    if income_level:
        query+= " AND income_level LIKE ?"
        params.append(f'%{income_level}%')

    query += " ORDER BY name LIMIT ? OFFSET ?"
    params.extend([limit, offset])
    cursor.execute(query, params)
    countries = cursor.fetchall()

    conn.close()

    return [dict(country) for country in countries]



@app.get("/countries/{country_name}", response_model=Country)
async def get_country(country_name:str):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = "SELECT * From countries WHERE name = ?"
    cursor.execute(query, (country_name, ))
    countries = cursor.fetchone()

    conn.close()
    if not countries:
        raise HTTPException(status_code=404, detail = 'Country Not Found')

    return dict(countries)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8001)