from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseDeliveries)
def read_deliveries(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve deliveries.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    deliveries = crud.deliveries.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.deliveries.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseDeliveries(**{'count': count, 'data': jsonable_encoder(deliveries)})
    return response


@router.post('/', response_model=schemas.Deliveries)
def create_deliveries(
        *,
        db: Session = Depends(deps.get_db),
        deliveries_in: schemas.DeliveriesCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new deliveries.
    """
    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_in)
    return deliveries


@router.put('/{deliveries_id}', response_model=schemas.Deliveries)
def update_deliveries(
        *,
        db: Session = Depends(deps.get_db),
        deliveries_id: int,
        deliveries_in: schemas.DeliveriesUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an deliveries.
    """
    deliveries = crud.deliveries.get(db=db, id=deliveries_id)
    if not deliveries:
        raise HTTPException(status_code=404, detail='Deliveries not found')
    deliveries = crud.deliveries.update(db=db, db_obj=deliveries, obj_in=deliveries_in)
    return deliveries


@router.get('/{deliveries_id}', response_model=schemas.Deliveries)
def read_deliveries(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        deliveries_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get deliveries by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    deliveries = crud.deliveries.get(db=db, id=deliveries_id, relations=relations, where=wheres)
    if not deliveries:
        raise HTTPException(status_code=404, detail='Deliveries not found')
    return deliveries


@router.delete('/{deliveries_id}', response_model=schemas.Msg)
def delete_deliveries(
        *,
        db: Session = Depends(deps.get_db),
        deliveries_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an deliveries.
    """
    deliveries = crud.deliveries.get(db=db, id=deliveries_id)
    if not deliveries:
        raise HTTPException(status_code=404, detail='Deliveries not found')
    deliveries = crud.deliveries.remove(db=db, id=deliveries_id)
    return schemas.Msg(msg='Deliveries deleted successfully')
