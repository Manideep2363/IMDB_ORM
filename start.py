from fastapi import FastAPI, Request
from orm_sessionmaker import SessionMakerForORM
from models import Base

app = FastAPI()
session = SessionMakerForORM().get_sessionmaker()

@app.put("/insert-data/")
async def insert_data(request: Request):
    payload = await request.json()
    session_obj =session()
    for rec in payload:
        session_obj.add(IMDB(
            _id = rec['_id']['$oid'],
            popularity = rec.get('popularity'),
            director = rec.get('director'),
            genre = rec.get('genre'),
            imdb_score = rec.get('imdb_score'),
            awards_won = rec.get('awards_won'),
            runtime_minutes = rec.get('runtime_minutes')
        ))
        session_obj.commit()
    session_obj.close()
    return {'status': 'Data inserted successfully'}
