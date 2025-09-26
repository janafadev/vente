from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponsePayements)
def read_payements(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve payements.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    payements = crud.payements.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.payements.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponsePayements(**{'count': count, 'data': jsonable_encoder(payements)})
    return response


@router.post('/', response_model=schemas.Payements)
def create_payements(
        *,
        db: Session = Depends(deps.get_db),
        payements_in: schemas.PayementsCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new payements.
    """
    payements = crud.payements.create(db=db, obj_in=payements_in)
    return payements


@router.put('/{payements_id}', response_model=schemas.Payements)
def update_payements(
        *,
        db: Session = Depends(deps.get_db),
        payements_id: int,
        payements_in: schemas.PayementsUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an payements.
    """
    payements = crud.payements.get(db=db, id=payements_id)
    if not payements:
        raise HTTPException(status_code=404, detail='Payements not found')
    payements = crud.payements.update(db=db, db_obj=payements, obj_in=payements_in)
    return payements


@router.get('/{payements_id}', response_model=schemas.Payements)
def read_payements(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        payements_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get payements by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    payements = crud.payements.get(db=db, id=payements_id, relations=relations, where=wheres)
    if not payements:
        raise HTTPException(status_code=404, detail='Payements not found')
    return payements


@router.delete('/{payements_id}', response_model=schemas.Msg)
def delete_payements(
        *,
        db: Session = Depends(deps.get_db),
        payements_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an payements.
    """
    payements = crud.payements.get(db=db, id=payements_id)
    if not payements:
        raise HTTPException(status_code=404, detail='Payements not found')
    payements = crud.payements.remove(db=db, id=payements_id)
    return schemas.Msg(msg='Payements deleted successfully')
