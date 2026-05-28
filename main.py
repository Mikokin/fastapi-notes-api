from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session

import models

from database import SessionLocal
from database import engine


models.Base.metadata.create_all(bind=engine)

app = FastAPI()


class NoteCreate(BaseModel):
    title: str
    content: str


@app.get("/")
def root():
    return {"message": "API is working"}


@app.post("/notes")
def create_note(note: NoteCreate):

    db: Session = SessionLocal()

    db_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(db_note)

    db.commit()

    db.refresh(db_note)

    db.close()

    return db_note


@app.get("/notes")
def get_notes():

    db: Session = SessionLocal()

    notes = db.query(models.Note).all()

    db.close()

    return notes


@app.get("/notes/{note_id}")
def get_note(note_id: int):

    db: Session = SessionLocal()

    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    db.close()

    return note