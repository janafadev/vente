from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseOrderDetails)
def read_order_details(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve order_details.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    order_details = crud.order_details.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.order_details.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseOrderDetails(**{'count': count, 'data': jsonable_encoder(order_details)})
    return response


@router.post('/', response_model=schemas.OrderDetails)
def create_order_details(
        *,
        db: Session = Depends(deps.get_db),
        order_details_in: schemas.OrderDetailsCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new order_details.
    """
    order_details = crud.order_details.create(db=db, obj_in=order_details_in)
    return order_details


@router.put('/{order_details_id}', response_model=schemas.OrderDetails)
def update_order_details(
        *,
        db: Session = Depends(deps.get_db),
        order_details_id: int,
        order_details_in: schemas.OrderDetailsUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an order_details.
    """
    order_details = crud.order_details.get(db=db, id=order_details_id)
    if not order_details:
        raise HTTPException(status_code=404, detail='OrderDetails not found')
    order_details = crud.order_details.update(db=db, db_obj=order_details, obj_in=order_details_in)
    return order_details


@router.get('/{order_details_id}', response_model=schemas.OrderDetails)
def read_order_details(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        order_details_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get order_details by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    order_details = crud.order_details.get(db=db, id=order_details_id, relations=relations, where=wheres)
    if not order_details:
        raise HTTPException(status_code=404, detail='OrderDetails not found')
    return order_details


@router.delete('/{order_details_id}', response_model=schemas.Msg)
def delete_order_details(
        *,
        db: Session = Depends(deps.get_db),
        order_details_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an order_details.
    """
    order_details = crud.order_details.get(db=db, id=order_details_id)
    if not order_details:
        raise HTTPException(status_code=404, detail='OrderDetails not found')
    order_details = crud.order_details.remove(db=db, id=order_details_id)
    return schemas.Msg(msg='OrderDetails deleted successfully')
