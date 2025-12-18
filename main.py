from fastapi import FastAPI

from database import engine
from models import Base
from routers.users import router as users_router
from routers.notes import router as notes_router
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield
    # Base.metadata.drop_all(bind=engine)


app = FastAPI(lifespan=lifespan)

app.include_router(users_router)
app.include_router(notes_router)
