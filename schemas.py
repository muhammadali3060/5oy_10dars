from typing import Optional

from pydantic import BaseModel


class JanrCreate(BaseModel):
    name:str


class JanrResponse(JanrCreate):
    id:int

    class Config:
        from_attributes=True


class FilmCreate(BaseModel):
    name:str
    janr_id:int

    image:Optional[str]=None
    video:Optional[str]=None





class FilmResponse(FilmCreate):
    id:int

    class Config:
        from_attributes=True