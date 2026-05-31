from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from logger import logger

import crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)


@router.post(
    "/",
    response_model=schemas.NoteResponse
)
def create_note(
    note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    result = crud.create_note(db, note)
    logger.info(f"Created note with id={result.id} title='{result.title}'")
    return result


@router.get(
    "/",
    response_model=List[schemas.NoteResponse]
)
def get_notes(
    db: Session = Depends(get_db)
):
    notes = crud.get_notes(db)
    logger.info(f"Fetched {len(notes)} notes")
    return notes

@router.get(
    "/{note_id}",
    response_model=schemas.NoteResponse
)
def get_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = crud.get_note(db, note_id)
    if note is None:
        logger.warning(f"Note with id={note_id} not found")
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    logger.info(f"Fetched note with id={note.id}")
    return note


@router.delete("/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = crud.delete_note(db, note_id)
    if note is None:
        logger.warning(f"Tried to delete non-existing note id={note_id}")
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    logger.info(f"Deleted note with id={note_id}")
    return {"message": "Note deleted"}

@router.put(
    "/{note_id}",
    response_model=schemas.NoteResponse
)
def update_note(
    note_id: int,
    updated_note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    note = crud.update_note(db, note_id, updated_note)
    if note is None:
        logger.warning(f"Tried to update non-existing note id={note_id}")
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    logger.info(f"Updated note with id={note.id}")
    return note