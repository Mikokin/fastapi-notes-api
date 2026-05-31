from fastapi import APIRouter
from fastapi import HTTPException

from sqlalchemy.orm import Session

import crud
import schemas

from database import SessionLocal


router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


@router.post("/")
def create_note(note: schemas.NoteCreate):

    db: Session = SessionLocal()

    result = crud.create_note(db, note)

    db.close()

    return result


@router.get("/")
def get_notes():

    db: Session = SessionLocal()

    result = crud.get_notes(db)

    db.close()

    return result


@router.get("/{note_id}")
def get_note(note_id: int):

    db: Session = SessionLocal()

    note = crud.get_note(db, note_id)

    db.close()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


@router.delete("/{note_id}")
def delete_note(note_id: int):

    db: Session = SessionLocal()

    note = crud.delete_note(db, note_id)

    db.close()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return {
        "message": "Note deleted"
    }


@router.put("/{note_id}")
def update_note(
    note_id: int,
    updated_note: schemas.NoteCreate
):

    db: Session = SessionLocal()

    note = crud.update_note(
        db,
        note_id,
        updated_note
    )

    db.close()

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note