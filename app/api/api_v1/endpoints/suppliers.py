from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseSuppliers)
def read_suppliers(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve suppliers.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    suppliers = crud.suppliers.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.suppliers.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseSuppliers(**{'count': count, 'data': jsonable_encoder(suppliers)})
    return response


@router.post('/', response_model=schemas.Suppliers)
def create_suppliers(
        *,
        db: Session = Depends(deps.get_db),
        suppliers_in: schemas.SuppliersCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new suppliers.
    """
    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_in)
    return suppliers


@router.put('/{suppliers_id}', response_model=schemas.Suppliers)
def update_suppliers(
        *,
        db: Session = Depends(deps.get_db),
        suppliers_id: int,
        suppliers_in: schemas.SuppliersUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an suppliers.
    """
    suppliers = crud.suppliers.get(db=db, id=suppliers_id)
    if not suppliers:
        raise HTTPException(status_code=404, detail='Suppliers not found')
    suppliers = crud.suppliers.update(db=db, db_obj=suppliers, obj_in=suppliers_in)
    return suppliers


@router.get('/{suppliers_id}', response_model=schemas.Suppliers)
def read_suppliers(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        suppliers_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get suppliers by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    suppliers = crud.suppliers.get(db=db, id=suppliers_id, relations=relations, where=wheres)
    if not suppliers:
        raise HTTPException(status_code=404, detail='Suppliers not found')
    return suppliers


@router.delete('/{suppliers_id}', response_model=schemas.Msg)
def delete_suppliers(
        *,
        db: Session = Depends(deps.get_db),
        suppliers_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an suppliers.
    """
    suppliers = crud.suppliers.get(db=db, id=suppliers_id)
    if not suppliers:
        raise HTTPException(status_code=404, detail='Suppliers not found')
    suppliers = crud.suppliers.remove(db=db, id=suppliers_id)
    return schemas.Msg(msg='Suppliers deleted successfully')
