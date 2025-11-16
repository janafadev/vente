# begin #
# ---write your code here--- #
# end #

from typing import Generator

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from pydantic import ValidationError
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.core import security
from app.core.config import settings
from app.db.session import SessionLocal


reusable_oauth2 = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator:
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(reusable_oauth2)
) -> models.Users:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )

    user = crud.users.get(db, id=token_data.id)
    if not user:
        raise HTTPException(status_code=403, detail="User not found")
    return user


def get_user(token: str) -> models.Users:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    return token_data


def get_token_info(token: str = Depends(reusable_oauth2)):
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = schemas.TokenPayload(**payload)
    except (jwt.JWTError, ValidationError):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    return token_data


def get_current_active_user(
    current_user: models.Users = Depends(get_current_user),
) -> models.Users:
    if not crud.users.is_active(current_user):
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


def get_current_active_superuser(
    current_user: models.Users = Depends(get_current_user),
) -> models.Users:
    if not crud.users.is_superuser(current_user):
        raise HTTPException(
            status_code=400, detail="The user doesn't have enough privileges"
        )
    return current_user


def get_current_supplier(
    current_user: models.Users = Depends(get_current_active_user),
    db: Session = Depends(get_db),
) -> models.Suppliers:
    """
    Vérifie que l'utilisateur actuel est un supplier et retourne ses informations de supplier.
    """
    supplier = crud.suppliers.get_by_user_id(db, user_id=current_user.id)
    if not supplier:
        raise HTTPException(
            status_code=403, 
            detail="L'utilisateur n'est pas un fournisseur"
        )
    return supplier


def verify_supplier_owns_product(
    product_id: int,
    current_supplier: models.Suppliers = Depends(get_current_supplier),
    db: Session = Depends(get_db),
) -> models.Products:
    """
    Vérifie que le supplier actuel possède le produit spécifié.
    """
    product = crud.products.get(db, id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Produit non trouvé")
    
    if product.supplier_id != current_supplier.id:
        raise HTTPException(
            status_code=403, 
            detail="Vous n'avez pas l'autorisation de modifier ce produit"
        )
    return product


# begin #
# ---write your code here--- #
# end #
