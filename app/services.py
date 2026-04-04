from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas
from typing import Optional


async def add_advertisement(
        session: AsyncSession,
        item_data: schemas.CreateAdvertisementRequest,
) -> models.Advertisement:
    new_item = models.Advertisement(**item_data.model_dump())
    session.add(new_item)
    await session.commit()
    await session.refresh(new_item)
    return new_item


async def get_advertisement(
        session: AsyncSession,
        item_id: int,
) -> models.Advertisement:
    stmt = select(models.Advertisement).where(models.Advertisement.id == item_id)
    result = await session.execute(stmt)
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'Advertisement with id {item_id} not found',
        )
    return item


async def update_advertisement(
        session: AsyncSession,
        item_id: int,
        update_data: schemas.UpdateAdvertisementRequest,
) -> models.Advertisement:
    item = await get_advertisement(session, item_id)
    update_dict = update_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(item, key, value)
    await session.commit()
    await session.refresh(item)
    return item


async def delete_advertisement(
        session: AsyncSession,
        item_id: int,
) -> None:
    item = await get_advertisement(session, item_id)
    await session.delete(item)
    await session.commit()


async def search_advertisements(
        session: AsyncSession,
        title: Optional[str] = None,
        description: Optional[str] = None,
        author: Optional[str] = None,
        price_min: Optional[float] = None,
        price_max: Optional[float] = None,
) -> list[models.Advertisement]:
    stmt = select(models.Advertisement)

    if title:
        stmt = stmt.where(models.Advertisement.title.ilike(f'%{title}%'))
    if description:
        stmt = stmt.where(models.Advertisement.description.ilike(f'%{description}%'))
    if author:
        stmt = stmt.where(models.Advertisement.author.ilike(f'%{author}%'))
    if price_min is not None:
        stmt = stmt.where(models.Advertisement.price >= price_min)
    if price_max is not None:
        stmt = stmt.where(models.Advertisement.price <= price_max)

    stmt = stmt.order_by(models.Advertisement.created_at.desc())
    result = await session.execute(stmt)
    return list(result.scalars().all())
