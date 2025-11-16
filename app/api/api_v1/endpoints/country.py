from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseCountry)
def read_country(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve country.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    country = crud.country.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.country.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseCountry(**{'count': count, 'data': jsonable_encoder(country)})
    return response


@router.post('/', response_model=schemas.Country)
def create_country(
        *,
        db: Session = Depends(deps.get_db),
        country_in: schemas.CountryCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new country.
    """
    country = crud.country.create(db=db, obj_in=country_in)
    return country


@router.put('/{country_id}', response_model=schemas.Country)
def update_country(
        *,
        db: Session = Depends(deps.get_db),
        country_id: int,
        country_in: schemas.CountryUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an country.
    """
    country = crud.country.get(db=db, id=country_id)
    if not country:
        raise HTTPException(status_code=404, detail='Country not found')
    country = crud.country.update(db=db, db_obj=country, obj_in=country_in)
    return country


@router.get('/{country_id}', response_model=schemas.Country)
def read_country(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        country_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get country by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    country = crud.country.get(db=db, id=country_id, relations=relations, where=wheres)
    if not country:
        raise HTTPException(status_code=404, detail='Country not found')
    return country


@router.delete('/{country_id}', response_model=schemas.Msg)
def delete_country(
        *,
        db: Session = Depends(deps.get_db),
        country_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an country.
    """
    country = crud.country.get(db=db, id=country_id)
    if not country:
        raise HTTPException(status_code=404, detail='Country not found')
    country = crud.country.remove(db=db, id=country_id)
    return schemas.Msg(msg='Country deleted successfully')
