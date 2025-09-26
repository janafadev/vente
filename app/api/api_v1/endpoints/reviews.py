from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseReviews)
def read_reviews(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve reviews.
    """
    relations = []
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    reviews = crud.reviews.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.reviews.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseReviews(**{'count': count, 'data': jsonable_encoder(reviews)})
    return response


@router.post('/', response_model=schemas.Reviews)
def create_reviews(
        *,
        db: Session = Depends(deps.get_db),
        reviews_in: schemas.ReviewsCreate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new reviews.
    """
    reviews = crud.reviews.create(db=db, obj_in=reviews_in)
    return reviews


@router.put('/{reviews_id}', response_model=schemas.Reviews)
def update_reviews(
        *,
        db: Session = Depends(deps.get_db),
        reviews_id: int,
        reviews_in: schemas.ReviewsUpdate,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an reviews.
    """
    reviews = crud.reviews.get(db=db, id=reviews_id)
    if not reviews:
        raise HTTPException(status_code=404, detail='Reviews not found')
    reviews = crud.reviews.update(db=db, db_obj=reviews, obj_in=reviews_in)
    return reviews


@router.get('/{reviews_id}', response_model=schemas.Reviews)
def read_reviews(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        reviews_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get reviews by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    reviews = crud.reviews.get(db=db, id=reviews_id, relations=relations, where=wheres)
    if not reviews:
        raise HTTPException(status_code=404, detail='Reviews not found')
    return reviews


@router.delete('/{reviews_id}', response_model=schemas.Msg)
def delete_reviews(
        *,
        db: Session = Depends(deps.get_db),
        reviews_id: int,
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an reviews.
    """
    reviews = crud.reviews.get(db=db, id=reviews_id)
    if not reviews:
        raise HTTPException(status_code=404, detail='Reviews not found')
    reviews = crud.reviews.remove(db=db, id=reviews_id)
    return schemas.Msg(msg='Reviews deleted successfully')
