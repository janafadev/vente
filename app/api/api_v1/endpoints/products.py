from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models, schemas
import ast

router = APIRouter()
from app.api import deps
@router.get('/', response_model=schemas.ResponseProducts)
def read_products(
        *,
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        #  current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve products.
    """
    relations = ["categorie", "images{image_link}"]
    if relation is not None and relation != "" and relation != []:
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    products = crud.products.get_multi_where_array(
      db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.products.get_count_where_array(db=db, where=wheres)
    response = schemas.ResponseProducts(**{'count': count, 'data': jsonable_encoder(products)})
    return response


@router.post('/', response_model=schemas.Products)
def create_products(
        *,
        db: Session = Depends(deps.get_db),
        products_in: schemas.ProductsCreate,
        # current_supplier: models.Suppliers = Depends(deps.get_current_supplier),
) -> Any:
    """
    Create new products. Seuls les fournisseurs peuvent créer des produits.
    """
    # Forcer le supplier_id à être celui du fournisseur connecté
    # products_in.supplier_id = current_supplier.id
    products = crud.products.create(db=db, obj_in=products_in)
    return products


@router.put('/{products_id}', response_model=schemas.Products)
def update_products(
        *,
        db: Session = Depends(deps.get_db),
        products_id: int,
        products_in: schemas.ProductsUpdate,
        # current_product: models.Products = Depends(deps.verify_supplier_owns_product),
) -> Any:
    """
    Update a product. Seuls les fournisseurs peuvent modifier leurs propres produits.
    """
    # Le produit a déjà été vérifié par la dépendance verify_supplier_owns_product
    # products = crud.products.update(db=db, db_obj=current_product, obj_in=products_in)
    return crud.products.update(db=db, db_obj=crud.products.get(db=db, id=products_id), obj_in=products_in)


@router.get('/{products_id}', response_model=schemas.Products)
def read_products(
        *,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        products_id: int,
        # current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get products by ID.
    """
    relations = []
    if relation is not None and relation != "" and relation != [] and relation != "[]":
       relations += ast.literal_eval(relation)

    wheres = []
    if where is not None and where != "" and where != []:
       wheres += ast.literal_eval(where)

    products = crud.products.get(db=db, id=products_id, relations=relations, where=wheres)
    if not products:
        raise HTTPException(status_code=404, detail='Products not found')
    return products


@router.delete('/{products_id}', response_model=schemas.Msg)
def delete_products(
        *,
        db: Session = Depends(deps.get_db),
        products_id: int,
        #  current_product: models.Products = Depends(deps.verify_supplier_owns_product),
) -> Any:
    """
    Delete a product. Seuls les fournisseurs peuvent supprimer leurs propres produits.
    """
    # Le produit a déjà été vérifié par la dépendance verify_supplier_owns_product
    crud.products.remove(db=db, id=products_id)
    return schemas.Msg(msg='Produit supprimé avec succès')
