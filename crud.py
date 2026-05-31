from sqlalchemy.orm import Session

import models
import schemas


def create_note(db: Session, note: schemas.NoteCreate):
    db_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    return db_note


def get_notes(db: Session):
    return db.query(models.Note).all()


def get_note(db: Session, note_id: int):
    return db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()


def delete_note(db: Session, note_id: int):
    note = get_note(db, note_id)

    if note:
        db.delete(note)
        db.commit()

    return note


def update_note(
    db: Session,
    note_id: int,
    updated_note: schemas.NoteCreate
):
    note = get_note(db, note_id)

    if note:
        note.title = updated_note.title
        note.content = updated_note.content

        db.commit()
        db.refresh(note)

    return note