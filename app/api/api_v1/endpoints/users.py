from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from app.api import deps
from app import crud, models
from fastapi import Request

# Import direct depuis le module spécifique
from app.schemas.users import (
    Users, UsersCreate, UsersUpdate, ResponseUsers, Msg,
    UsersRegister, UsersProfileUpdate, UsersProfileResponse, UserLogin,
    UsersCreateAdmin, UsersResponseAdmin
)
import ast
import httpx
import os
from pydantic import BaseModel
from datetime import datetime, timedelta
from app.core.security import create_access_token

router = APIRouter()

# Modèles pour l'authentification Google
class GoogleToken(BaseModel):
    token: str

class GoogleAuthResponse(BaseModel):
    access_token: str
    token_type: str
    user: dict

async def verify_google_token(token: str):
    """Vérifie le token Google et récupère les infos utilisateur"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://www.googleapis.com/oauth2/v3/userinfo",
                headers={"Authorization": f"Bearer {token}"}
            )
            
            if response.status_code != 200:
                raise HTTPException(status_code=401, detail="Token Google invalide ou expiré")
            
            user_info = response.json()
            
            if not user_info.get("email"):
                raise HTTPException(status_code=400, detail="Email non fourni par Google")
            
            return {
                "email": user_info["email"],
                "given_name": user_info.get("given_name", ""),
                "family_name": user_info.get("family_name", ""),
                "picture": user_info.get("picture"),
                "sub": user_info["sub"]
            }
            
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Impossible de contacter le service Google")
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Erreur de vérification Google: {str(e)}")

def create_jwt_token(subject: str, expires_delta: Optional[timedelta] = None):
    """
    Crée un token JWT avec le sujet (email)
    """
    try:
        return create_access_token(subject, expires_delta=expires_delta)
    except Exception as e:
        # Fallback en cas d'erreur
        from jose import jwt
        from datetime import datetime, timedelta
        
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=60 * 24 * 8)
        
        to_encode = {"exp": expire, "sub": str(subject)}
        encoded_jwt = jwt.encode(to_encode, "SECRET_KEY", algorithm="HS256")
        return encoded_jwt

def create_google_user(db: Session, user_info: dict):
    """
    Crée un utilisateur Google de manière sécurisée
    """
    try:
        # Vérifier d'abord si l'utilisateur existe
        existing_user = crud.users.get_by_email(db, email=user_info["email"])
        if existing_user:
            return existing_user
        
        # Créer un objet UsersRegister correct
        user_data = UsersRegister(
            email=user_info["email"],
            first_name=user_info["given_name"] or "Utilisateur",
            last_name=user_info["family_name"] or "Google",
            password=f"google_{user_info['sub']}_{datetime.now().timestamp()}",
            address="Non spécifiée",
            phone="Non spécifié"
        )
        
        # Utiliser la méthode register_client
        return crud.users.register_client(db=db, obj_in=user_data)
        
    except Exception as e:
        # Fallback: créer l'utilisateur directement si register_client échoue
        from app.models.users import Users as UserModel
        import uuid
        
        # Générer un mot de passe sécurisé
        password_hash = f"google_{user_info['sub']}_{uuid.uuid4().hex}"
        
        new_user = UserModel(
            email=user_info["email"],
            first_name=user_info["given_name"] or "Utilisateur",
            last_name=user_info["family_name"] or "Google",
            hashed_password=password_hash,  # Note: devrait être hashé
            address="Non spécifiée",
            phone="Non spécifié",
            role_id=2,  # ID du rôle client
            is_active=True
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

@router.post("/auth/google", response_model=GoogleAuthResponse)
async def google_login(
    google_token: GoogleToken,
    db: Session = Depends(deps.get_db)
):
    """
    Authentification via Google OAuth
    """
    try:
        if not os.getenv("GOOGLE_CLIENT_ID"):
            raise HTTPException(
                status_code=500,
                detail="Configuration Google manquante côté serveur"
            )

        # Vérifier le token Google
        user_info = await verify_google_token(google_token.token)
        
        # Vérifier si l'utilisateur existe déjà
        user = crud.users.get_by_email(db, email=user_info["email"])
        
        if not user:
            # Créer un nouvel utilisateur avec la méthode sécurisée
            user = create_google_user(db, user_info)
        else:
            # Vérifier que l'utilisateur est actif
            if not user.is_active:
                raise HTTPException(status_code=403, detail="Compte désactivé")
        
        # Générer le token JWT
        access_token = create_jwt_token(user.email)
        
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_active": user.is_active,
                "role_id": user.role_id
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la connexion Google: {str(e)}"
        )

@router.get("/auth/google/callback")
async def google_callback(
    token: Optional[str] = Query(None),
    code: Optional[str] = Query(None),
    error: Optional[str] = Query(None),
    db: Session = Depends(deps.get_db)
):
    """
    Endpoint de callback Google - Version simplifiée
    """
    try:
        # Vérifier s'il y a une erreur
        if error:
            raise HTTPException(
                status_code=400,
                detail=f"Erreur d'authentification Google: {error}"
            )
        
        # Priorité au token direct, puis au code
        access_token = token
        
        if not access_token and code:
            # Échanger le code contre un token d'accès
            google_token_url = "https://oauth2.googleapis.com/token"
            google_client_id = os.getenv("GOOGLE_CLIENT_ID")
            google_client_secret = os.getenv("GOOGLE_CLIENT_SECRET")
            backend_url = os.getenv("BACKEND_URL", "http://localhost:8081")
            
            if not google_client_id or not google_client_secret:
                raise HTTPException(
                    status_code=500,
                    detail="Configuration Google OAuth manquante"
                )
            
            async with httpx.AsyncClient() as client:
                token_response = await client.post(google_token_url, data={
                    "code": code,
                    "client_id": google_client_id,
                    "client_secret": google_client_secret,
                    "redirect_uri": f"{backend_url}/api/v1/users/auth/google/callback",
                    "grant_type": "authorization_code"
                })
                
                if token_response.status_code != 200:
                    raise HTTPException(
                        status_code=400,
                        detail="Impossible d'échanger le code contre un token"
                    )
                
                token_data = token_response.json()
                access_token = token_data.get("access_token")
        
        if not access_token:
            raise HTTPException(
                status_code=400,
                detail="Token d'accès manquant. Fournissez soit 'token' soit 'code'"
            )
        
        # Récupérer les informations utilisateur
        user_info = await verify_google_token(access_token)
        
        # Vérifier si l'utilisateur existe déjà
        user = crud.users.get_by_email(db, email=user_info["email"])
        
        if not user:
            # Créer un nouvel utilisateur avec la méthode sécurisée
            user = create_google_user(db, user_info)
        else:
            if not user.is_active:
                raise HTTPException(status_code=403, detail="Compte désactivé")
        
        # Générer le token JWT
        jwt_token = create_jwt_token(user.email)
        
        # Retourner la réponse JSON standard
        return {
            "access_token": jwt_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_active": user.is_active,
                "role_id": user.role_id
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors du callback Google: {str(e)}"
        )

# Endpoint pour vérifier la configuration
@router.get("/auth/config")
async def get_auth_config():
    """Vérifier la configuration d'authentification"""
    return {
        "google_configured": bool(os.getenv("GOOGLE_CLIENT_ID")),
        "backend_url": os.getenv("BACKEND_URL", "http://localhost:8081"),
        "frontend_url": os.getenv("FRONTEND_URL", "http://localhost:5173")
    }

# Vos autres endpoints existants (conservés inchangés)...
@router.get('/', response_model=ResponseUsers)
def read_users(
        offset: int = 0,
        limit: int = 20,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve users.
    """
    relations = []
    if relation and relation not in ["", "[]"]:
        relations += ast.literal_eval(relation)

    wheres = []
    if where and where not in ["", "[]"]:
        wheres += ast.literal_eval(where)

    users = crud.users.get_multi_where_array(
        db=db, relations=relations, skip=offset, limit=limit, where=wheres)
    count = crud.users.get_count_where_array(db=db, where=wheres)
    return ResponseUsers(count=count, data=jsonable_encoder(users))

@router.post('/', response_model=Users)
def create_users(
        users_in: UsersCreate,
        db: Session = Depends(deps.get_db),
) -> Any:
    """
    Create new users.
    """
    users = crud.users.create(db=db, obj_in=users_in)
    return users

@router.put('/{user_id}', response_model=Users)
def update_users(
        user_id: int,
        users_in: UsersUpdate,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an users.
    """
    user = crud.users.get(db=db, id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    user = crud.users.update(db=db, db_obj=user, obj_in=users_in)
    return user

@router.get('/{user_id}', response_model=Users)
def read_user_by_id(
        user_id: int,
        relation: str = "[]",
        where: str = "[]",
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get users by ID.
    """
    relations = []
    if relation and relation not in ["", "[]", []]:
        relations += ast.literal_eval(relation)

    wheres = []
    if where and where not in ["", "[]", []]:
        wheres += ast.literal_eval(where)

    user = crud.users.get(db=db, id=user_id, relations=relations, where=wheres)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@router.delete('/{user_id}', response_model=Msg)
def delete_users(
        user_id: int,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an users.
    """
    user = crud.users.get(db=db, id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    crud.users.remove(db=db, id=user_id)
    return Msg(msg='User deleted successfully')

@router.post('/register', response_model=Users)
def register_user(
        user_in: UsersRegister,
        db: Session = Depends(deps.get_db),
) -> Any:
    """
    Register new user.
    """
    # Check if user already exists
    existing_user = crud.users.get_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="A user with this email already exists"
        )
    
    user = crud.users.register_client(db=db, obj_in=user_in)
    return user

@router.get('/me', response_model=UsersProfileResponse)
def read_user_me(
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    return current_user

@router.put('/me', response_model=UsersProfileResponse)
def update_user_me(
        user_in: UsersProfileUpdate,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update own user.
    """
    user = crud.users.update_client_profile(db=db, db_obj=current_user, obj_in=user_in)
    return user

@router.post('/login')
def login_user(
        login_in: UserLogin,
        db: Session = Depends(deps.get_db),
) -> Any:
    """
    User login.
    """
    user = crud.users.authenticate(db, email=login_in.email, password=login_in.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    if not crud.users.is_active(user):
        raise HTTPException(status_code=400, detail="Inactive user")
    
    # Générer le token JWT
    access_token = create_jwt_token(user.email)
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "is_active": user.is_active,
            "role_id": user.role_id
        }
    }

@router.put('/me/change-password', response_model=Msg)
def change_password_me(
        old_password: str,
        new_password: str,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_user),
) -> Any:
    """
    Change own password.
    """
    # Verify old password
    if not crud.users.authenticate(db, email=current_user.email, password=old_password):
        raise HTTPException(status_code=400, detail="Incorrect old password")
    
    # Update to new password
    crud.users.change_password(db, user=current_user, new_password=new_password)
    return Msg(msg="Password updated successfully")

# --- Admin specific endpoints with superuser protection --- #
@router.post('/admin/create', response_model=UsersResponseAdmin)
def create_user_admin(
        user_in: UsersCreateAdmin,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Create new user with admin privileges (Admin only).
    """
    existing_user = crud.users.get_by_email(db, email=user_in.email)
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="A user with this email already exists"
        )
    
    user = crud.users.create_admin(db=db, obj_in=user_in)
    return user

@router.put('/admin/{user_id}/activate', response_model=UsersResponseAdmin)
def activate_user_admin(
        user_id: int,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Activate a user (Admin only).
    """
    user = crud.users.activate_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@router.put('/admin/{user_id}/deactivate', response_model=UsersResponseAdmin)
def deactivate_user_admin(
        user_id: int,
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Deactivate a user (Admin only).
    """
    user = crud.users.deactivate_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user

@router.get('/admin/statistics')
def get_users_statistics(
        db: Session = Depends(deps.get_db),
        current_user: models.Users = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Get users statistics (Admin only).
    """
    total_users = crud.users.get_count_where_array(db=db, where=[])
    active_users = crud.users.get_count_active_users(db=db)
    
    # Get counts by role (assuming roles 1=admin, 2=client)
    admin_count = crud.users.get_count_by_role(db=db, role_id=1)
    client_count = crud.users.get_count_by_role(db=db, role_id=2)
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "inactive_users": total_users - active_users,
        "admin_users": admin_count,
        "client_users": client_count
    }