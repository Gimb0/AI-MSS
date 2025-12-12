from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from typing import List, Optional
from datetime import datetime
import os

app = FastAPI()

DB_FILE = "models.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS models (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            path TEXT NOT NULL,
            description TEXT,
            type TEXT,
            active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

init_db()

class ModelBase(BaseModel):
    name: str
    path: str
    description: Optional[str] = None
    type: Optional[str] = "onnx"
    active: bool = True

class ModelCreate(ModelBase):
    pass

class Model(ModelBase):
    id: int
    created_at: str

    class Config:
        from_attributes = True

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

@app.post("/models", response_model=Model)
def add_model(model: ModelCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO models (name, path, description, type, active) VALUES (?, ?, ?, ?, ?)",
            (model.name, model.path, model.description, model.type, model.active)
        )
        conn.commit()
        model_id = cursor.lastrowid
        
        # Fetch the created model to return it with generated fields
        cursor.execute("SELECT * FROM models WHERE id = ?", (model_id,))
        row = cursor.fetchone()
        
        return dict(row)
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="Model with this name already exists")
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        conn.close()

@app.get("/models", response_model=List[Model])
def list_models():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM models")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
