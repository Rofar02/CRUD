from pydantic import BaseModel, ConfigDict


class CreateUser(BaseModel):
    name: str


class UserResponse(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True)


class CreateNote(BaseModel):
    name: str
    entry: str
    user_id: int


class NoteResponse(BaseModel):
    id: int
    name: str
    entry: str
    user_id: int
    model_config = ConfigDict(from_attributes=True)


class UpdateUser(BaseModel):
    name: str | None = None


class UpdateNote(BaseModel):
    name: str | None = None
    entry: str | None = None
    user_id: int | None = None
