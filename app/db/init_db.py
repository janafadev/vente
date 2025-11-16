from sqlalchemy.orm import Session

from app import crud, schemas
from app.core.config import settings
from app.db import base  # noqa: F401
from app.db.base import Base
from app.db.session import engine

# make sure all SQL Alchemy models are imported (app.db.base) before initializing DB
# otherwise, SQL Alchemy might fail to initialize relationships properly
# for more details: https://github.com/tiangolo/full-stack-fastapi-postgresql/issues/28
# Base.metadata.create_all(bind=engine)


def init_db(db: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next line
    Base.metadata.create_all(bind=engine)

    user = crud.users.get_by_email(db, email=settings.FIRST_SUPERUSER)
    if not user:
        user_in = schemas.UsersCreate(
            email=settings.FIRST_SUPERUSER,
            last_name=settings.LAST_NAME_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_active=True,
            address="",
            is_superuser=True,
        )
        user = crud.users.create(db, obj_in=user_in) 
    # noqa: F841
    country = crud.country.get_multi_where_array(db=db)
    if len(country)==0:
        for country in settings.LIST_COUNTRY:
            country_in=schemas.CountryCreate(
                name=country['name'],
                code=country['code'])
            country =crud.country.create(db=db, obj_in=country_in)
        
