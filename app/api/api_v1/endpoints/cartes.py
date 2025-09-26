from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseCartes)
def read_cartes(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve cartes.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    cartes = crud.cartes.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.cartes.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseCartes(**{'count': count, 'data': jsonable_encoder(cartes)})
    return response


@router.post('/', response_model=schemas.Cartes)
def create_cartes(
        *,
        db: Session = Depends(deps.get_db),
        cartes_in: schemas.CartesCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new cartes.
    """
    cartes = crud.cartes.create(db=db, obj_in=cartes_in)
    return cartes


@router.put('/{cartes_id}', response_model=schemas.Cartes)
def update_cartes(
        *,
        db: Session = Depends(deps.get_db),
        cartes_id: int,
        cartes_in: schemas.CartesUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an cartes.
    """
    cartes = crud.cartes.get(db=db, id=cartes_id)
    if not cartes:
        raise HTTPException(status_code=404, detail='Cartes not found')
    cartes = crud.cartes.update(db=db, db_obj=cartes, obj_in=cartes_in)
    return cartes


@router.get('/{cartes_id}', response_model=schemas.Cartes)
def read_cartes(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        cartes_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get cartes by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    cartes = crud.cartes.get(db=db, id=cartes_id, relations=relations, where=wheres)
    if not cartes:
        raise HTTPException(status_code=404, detail='Cartes not found')
    return cartes


@router.delete('/{cartes_id}', response_model=schemas.Msg)
def delete_cartes(
        *,
        db: Session = Depends(deps.get_db),
        cartes_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an cartes.
    """
    cartes = crud.cartes.get(db=db, id=cartes_id)
    if not cartes:
        raise HTTPException(status_code=404, detail='Cartes not found')
    cartes = crud.cartes.remove(db=db, id=cartes_id)
    return schemas.Msg(msg='Cartes deleted successfully')
