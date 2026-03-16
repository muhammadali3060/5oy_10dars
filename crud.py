from pathlib import Path
import shutil

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException,UploadFile

from models import Janr,Film
from schemas import JanrCreate,JanrResponse,FilmCreate,FilmResponse

from database import MEDIA_DIR

async def create_janr(janr:JanrCreate,db:AsyncSession)->JanrResponse:
    db_janr=Janr(**janr.model_dump())
    db.add(db_janr)
    await db.commit()
    await db.refresh(db_janr)
    return JanrResponse.model_validate(db_janr)

async def read_janrs(db:AsyncSession)->list[JanrResponse]:
    stmt=await db.execute(select(Janr))
    db_janrs=stmt.scalars().all()
    return [JanrResponse.model_validate(db_janr) for db_janr in db_janrs]


async def read_janr(janr_id:int,db:AsyncSession)->JanrResponse:
    db_janr=await db.get(Janr,janr_id)
    if db_janr is  None:
        raise HTTPException(status_code=404,detail="janr not found")
    return JanrResponse.model_validate(db_janr)


async def update_janr(janr_id:int,janr:JanrCreate,db:AsyncSession)->JanrResponse:
    db_janr=await db.get(Janr,janr_id)
    if db_janr is  None:
        raise HTTPException(status_code=404,detail="janr not found")

    for attr,value in janr.model_dump().items():
        setattr(db_janr,attr,value)
    await db.commit()
    await db.refresh(db_janr)

    return JanrResponse.model_validate(db_janr)


async def delete_janr(janr_id:int,db:AsyncSession)->dict:
    db_janr=await db.get(Janr,janr_id)
    if db_janr is  None:
        raise HTTPException(status_code=404,detail="janr not found")

    await db.delete(db_janr)
    await db.commit()
    return {"message":"janr deleted successfully!!!"}


#-----------------------------film
async def create_film(film:FilmCreate,db:AsyncSession,image:UploadFile=None,video:UploadFile=None)->FilmResponse:

    if image:
        image_extension=image.filename.lower().split('.')[-1]
        if image_extension not in ["jpg","png"]:
            raise HTTPException(status_code=400,detail="only \'jpg\' and \'png\' files are allowed")

    if video:
        video_extension=video.filename.lower().split('.')[-1]
        if video_extension not in ["mp4","avi"]:
            raise HTTPException(status_code=400,detail="only \'jpg\' and \'png\' files are allowed")



    db_film=Film(**film.model_dump())
    db.add(db_film)
    await db.commit()
    await db.refresh(db_film)

    if image:
        image_path=Path(MEDIA_DIR) / f"films_{db_film.id}_image.{image_extension}"
        with image_path.open("wb") as buffer:
            shutil.copyfileobj(image.file, buffer)
        db_film.image=str(image_path)

    if video:
        video_path=Path(MEDIA_DIR) / f"films_{db_film.id}_video.{video_extension}"
        with video_path.open("wb") as buffer:
            shutil.copyfileobj(video.file, buffer)
        db_film.video=str(video_path)

    await db.commit()
    await db.refresh(db_film)
    return FilmResponse.model_validate(db_film)

async def read_films(db:AsyncSession)->list[FilmResponse]:
    stmt=await db.execute(select(Film))
    db_films=stmt.scalars().all()
    return [FilmResponse.model_validate(db_film) for db_film in db_films]

async def read_film(film_id:int,db:AsyncSession)->FilmResponse:
    db_film=await db.get(Film,film_id)
    if db_film is  None:
        raise HTTPException(status_code=404,detail="film not found")
    return FilmResponse.model_validate(db_film)

async def update_film(film_id:int,film:FilmCreate,db:AsyncSession)->FilmResponse:
    db_film=await db.get(Film,film_id)
    if db_film is  None:
        raise HTTPException(status_code=404,detail="film not found")

    for attr,value in film.model_dump().items():
        setattr(db_film,attr,value)
    await db.commit()
    await db.refresh(db_film)

    return FilmResponse.model_validate(db_film)


async def delete_film(film_id:int,db:AsyncSession)->dict:
    db_film=await db.get(Film,film_id)
    if db_film is  None:
        raise HTTPException(status_code=404,detail="film not found")

    await db.delete(db_film)
    await db.commit()
    return {"message":"film deleted successfully!!!"}


