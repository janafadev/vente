from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseRoles)
def read_roles(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve roles.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    roles = crud.roles.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.roles.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseRoles(**{'count': count, 'data': jsonable_encoder(roles)})
    return response


@router.post('/', response_model=schemas.Roles)
def create_roles(
        *,
        db: Session = Depends(deps.get_db),
        roles_in: schemas.RolesCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new roles.
    """
    roles = crud.roles.create(db=db, obj_in=roles_in)
    return roles


@router.put('/{roles_id}', response_model=schemas.Roles)
def update_roles(
        *,
        db: Session = Depends(deps.get_db),
        roles_id: int,
        roles_in: schemas.RolesUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an roles.
    """
    roles = crud.roles.get(db=db, id=roles_id)
    if not roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    roles = crud.roles.update(db=db, db_obj=roles, obj_in=roles_in)
    return roles


@router.get('/{roles_id}', response_model=schemas.Roles)
def read_roles(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        roles_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get roles by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    roles = crud.roles.get(db=db, id=roles_id, relations=relations, where=wheres)
    if not roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    return roles


@router.delete('/{roles_id}', response_model=schemas.Msg)
def delete_roles(
        *,
        db: Session = Depends(deps.get_db),
        roles_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an roles.
    """
    roles = crud.roles.get(db=db, id=roles_id)
    if not roles:
        raise HTTPException(status_code=404, detail='Roles not found')
    roles = crud.roles.remove(db=db, id=roles_id)
    return schemas.Msg(msg='Roles deleted successfully')
