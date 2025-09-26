from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseImages)
def read_images(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve images.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    images = crud.images.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.images.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseImages(**{'count': count, 'data': jsonable_encoder(images)})
    return response


@router.post('/', response_model=schemas.Images)
def create_images(
        *,
        db: Session = Depends(deps.get_db),
        images_in: schemas.ImagesCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new images.
    """
    images = crud.images.create(db=db, obj_in=images_in)
    return images


@router.put('/{images_id}', response_model=schemas.Images)
def update_images(
        *,
        db: Session = Depends(deps.get_db),
        images_id: int,
        images_in: schemas.ImagesUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an images.
    """
    images = crud.images.get(db=db, id=images_id)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    images = crud.images.update(db=db, db_obj=images, obj_in=images_in)
    return images


@router.get('/{images_id}', response_model=schemas.Images)
def read_images(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        images_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get images by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    images = crud.images.get(db=db, id=images_id, relations=relations, where=wheres)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    return images


@router.delete('/{images_id}', response_model=schemas.Msg)
def delete_images(
        *,
        db: Session = Depends(deps.get_db),
        images_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an images.
    """
    images = crud.images.get(db=db, id=images_id)
    if not images:
        raise HTTPException(status_code=404, detail='Images not found')
    images = crud.images.remove(db=db, id=images_id)
    return schemas.Msg(msg='Images deleted successfully')
