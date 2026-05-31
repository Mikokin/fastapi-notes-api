from fastapi import FastAPI

import models

from database import engine
from routers.notes import router as notes_router


models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def root():
    return {"message": "API is working"}


app.include_router(notes_router)