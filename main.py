from fastapi import FastAPI,Depends,UploadFile,Form,Body
import uvicorn
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.staticfiles import StaticFiles
from database import Base, engine, get_db, MEDIA_DIR
import crud
import schemas
from schemas import FilmCreate


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app=FastAPI()
app.mount(f"/{MEDIA_DIR}",StaticFiles(directory=MEDIA_DIR),name='media')

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post("/janrs/",response_model=schemas.JanrResponse)
async def create_janr_endpoint(janr:schemas.JanrResponse,db:AsyncSession=Depends(get_db)):
    return await crud.create_janr(janr, db)

@app.get("/janrs/",response_model=list[schemas.JanrResponse])
async def read_janrs_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_janrs(db)


@app.get("/janrs/{janr_id}/",response_model=schemas.JanrResponse)
async def read_janr_endpoint(janr_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.read_janr(janr_id, db)

@app.put("/janrs/{janr_id}/",response_model=schemas.JanrResponse)
async def update_janr_endpoint(janr_id:int,janr:schemas.JanrCreate,db:AsyncSession=Depends(get_db)):
    return await crud.update_janr(janr_id, janr, db)

@app.delete("/janrs/{janr_id}/",response_model=dict)
async def delete_janr_endpoint(janr_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.delete_janr(janr_id, db)

#-----------------film
@app.post("/films/",response_model=schemas.FilmResponse)
async def create_film_endpoint(name:str=Form(...),
                              janr_id:int =Form(...),
                              db:AsyncSession=Depends(get_db),
                              image:UploadFile=None,
                              video:UploadFile=None,
                              pdf:UploadFile=None
                              ):
    film=FilmCreate(name=name, janr_id=janr_id)
    return await crud.create_film(film, db,image, video)

@app.get("/films/",response_model=list[schemas.FilmResponse])
async def read_films_endpoint(db:AsyncSession=Depends(get_db)):
    return await crud.read_films(db)


@app.get("/films/{film_id}/",response_model=schemas.FilmResponse)
async def read_film_endpoint(film_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.read_film(film_id, db)

@app.put("/films/{film_id}/",response_model=schemas.FilmResponse)
async def update_film_endpoint(film_id:int,film:schemas.FilmCreate,db:AsyncSession=Depends(get_db)):
    return await crud.update_film(film_id, film, db)

@app.delete("/films/{film_id}/",response_model=dict)
async def delete_film_endpoint(film_id:int,db:AsyncSession=Depends(get_db)):
    return await crud.delete_film(film_id, db)


if __name__ == '__main__':
    uvicorn.run(app)