from fastapi import FastAPI, Depends, Query
from .lifespan import lifespan
from . import models
from . import schemas
from typing import Annotated, Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from .dependencies import get_db_session
from .services import add_advertisement,get_advertisement,update_advertisement,delete_advertisement, search_advertisements

app = FastAPI(
    title="Advertisement Service",
    description="Сервис объявлений о купле-продаже",
    version="1.0.0",
    lifespan=lifespan,
)

SessionDep = Annotated[AsyncSession, Depends(get_db_session)]


@app.post(
    '/advertisement',
    response_model=schemas.CreateAdvertisementResponse,
    status_code=201,
    summary='Создать объявление',
)
async def create_advertisement(
        data: schemas.CreateAdvertisementRequest,
        session: SessionDep,
):
    item = await add_advertisement(session, data)
    return schemas.CreateAdvertisementResponse(id=item.id)


@app.get(
    '/advertisement',
    response_model=List[schemas.GetAdvertisementResponse],
    summary='Поиск объявлений по полям',
)
async def search_advertisements_route(
        session: SessionDep,
        title: Optional[str] = Query(None, description='Поиск по заголовку (частичное совпадение)'),
        description: Optional[str] = Query(None, description='Поиск по описанию (частичное совпадение)'),
        author: Optional[str] = Query(None, description='Поиск по автору (частичное совпадение)'),
        price_min: Optional[float] = Query(None, ge=0, description='Минимальная цена'),
        price_max: Optional[float] = Query(None, ge=0, description='Максимальная цена'),
):
    items = await search_advertisements(session, title, description, author, price_min, price_max)
    return [schemas.GetAdvertisementResponse(**item.to_dict()) for item in items]


@app.get(
    '/advertisement/{advertisement_id}',
    response_model=schemas.GetAdvertisementResponse,
    summary='Получить объявление по ID',
)
async def get_advertisement_route(
        advertisement_id: int,
        session: SessionDep,
):
    item = await get_advertisement(session, advertisement_id)
    return schemas.GetAdvertisementResponse(**item.to_dict())


@app.patch(
    '/advertisement/{advertisement_id}',
    response_model=schemas.UpdateAdvertisementResponse,
    summary='Обновить объявление',
)
async def update_advertisement_route(
        advertisement_id: int,
        update_data: schemas.UpdateAdvertisementRequest,
        session: SessionDep,
):
    item = await update_advertisement(session, advertisement_id, update_data)
    return schemas.UpdateAdvertisementResponse(**item.to_dict())


@app.delete(
    '/advertisement/{advertisement_id}',
    response_model=schemas.OKResponse,
    summary='Удалить объявление',
)
async def delete_advertisement_route(
        advertisement_id: int,
        session: SessionDep,
):
    await delete_advertisement(session, advertisement_id)
    return schemas.OKResponse()
