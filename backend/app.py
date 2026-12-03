from pathlib import Path
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title="HidroVigIA experimental")
def connect():
    db=sqlite3.connect(ROOT/"database/local.db")
    db.row_factory=sqlite3.Row
    db.executescript((ROOT/"database/schema.sql").read_text())
    return db
class Reading(BaseModel):
    site:str=Field(min_length=1,max_length=120)
    ph:float=Field(ge=0,le=14)
    ntu:float=Field(ge=0)
    temp:float=Field(ge=-10,le=100)
    ec:float=Field(ge=0)
    source:Literal["simulado","experimental"]="simulado"
@app.get("/health")
def health(): return {"status":"ok"}
@app.post("/readings",status_code=201)
def create(r:Reading):
    db=connect()
    try:
        cur=db.execute("INSERT INTO readings(site,ph,ntu,temp,ec,source) VALUES(?,?,?,?,?,?)",(r.site,r.ph,r.ntu,r.temp,r.ec,r.source));db.commit()
        return {"id":cur.lastrowid}
    finally: db.close()
@app.get("/readings")
def readings():
    db=connect()
    try: return [dict(r) for r in db.execute("SELECT * FROM readings ORDER BY id DESC LIMIT 1000")]
    finally: db.close()
