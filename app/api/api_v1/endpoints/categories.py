from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseCategories)
def read_categories(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        # current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve categories.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    categories = crud.categories.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.categories.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseCategories(**{'count': count, 'data': jsonable_encoder(categories)})
    return response


@router.post('/', response_model=schemas.Categories)
def create_categories(
        *,
        db: Session = Depends(deps.get_db),
        categories_in: schemas.CategoriesCreate,

    #current_user: models.Users = Depends(deps.get_current_active_user),

) -> Any:
    """
    Create new categories.
    """
    categories = crud.categories.create(db=db, obj_in=categories_in)
    return categories


@router.put('/{categories_id}', response_model=schemas.Categories)
def update_categories(
        *,
        db: Session = Depends(deps.get_db),
        categories_id: int,
        categories_in: schemas.CategoriesUpdate,
        # current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an categories.
    """
    categories = crud.categories.get(db=db, id=categories_id)
    if not categories:
        raise HTTPException(status_code=404, detail='Categories not found')
    categories = crud.categories.update(db=db, db_obj=categories, obj_in=categories_in)
    return categories


@router.get('/{categories_id}', response_model=schemas.Categories)
def read_categories(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        categories_id: int,
        # current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get categories by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    categories = crud.categories.get(db=db, id=categories_id, relations=relations, where=wheres)
    if not categories:
        raise HTTPException(status_code=404, detail='Categories not found')
    return categories


@router.delete('/{categories_id}', response_model=schemas.Msg)
def delete_categories(
        *,
        db: Session = Depends(deps.get_db),
        categories_id: int,
        # current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an categories.
    """
    categories = crud.categories.get(db=db, id=categories_id)
    if not categories:
        raise HTTPException(status_code=404, detail='Categories not found')
    categories = crud.categories.remove(db=db, id=categories_id)
    return schemas.Msg(msg='Categories deleted successfully')
