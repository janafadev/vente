# begin #
# ---write your code here--- #
# end #

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.crud.base import CRUDBase
from app.models.users import Users
from app.schemas.users import UsersCreate, UsersUpdate, UsersCreateAdmin, UsersRegister, UsersProfileUpdate

from app.core.security import get_password_hash, verify_password
from fastapi.encoders import jsonable_encoder

class CRUDUsers(CRUDBase[Users, UsersCreate, UsersUpdate]):
    def get_by_id(self, db: Session, *, id: int) -> Optional[Users]:
        return db.query(Users).filter(Users.id == id).first()

    def get_multi(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Users]:
        return db.query(Users).offset(skip).limit(limit).all()

    def get_by_field(self, db: Session, *, field: str, value: Any) -> Optional[Users]:
        return db.query(Users).filter(getattr(Users, field) == value).first()

    def delete(self, db: Session, *, id: int) -> Users:
        obj = db.query(Users).filter(Users.id == id).first()
        db.delete(obj)
        db.commit()
        return obj

    def get_by_email(self, db: Session, *, email: str) -> Optional[Users]:
        return db.query(Users).filter(Users.email == email).first()

    def is_superuser(self, user: Users) -> bool:
        # Assuming role_id 1 is for superuser/admin
        return user.role_id == 1

    def is_active(self, user: Users) -> bool:
        return user.is_active

    def authenticate(self, db: Session, *, email: str, password: str) -> Optional[Users]:
        user = self.get_by_email(db, email=email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def create(self, db: Session, *, obj_in: UsersCreate) -> Users:
        obj_data = jsonable_encoder(obj_in)
        pass_value = obj_data.pop('password')
        db_obj = Users(hashed_password=get_password_hash(pass_value), **obj_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    # --- Admin Methods --- #
    def create_admin(self, db: Session, *, obj_in: UsersCreateAdmin) -> Users:
        """Create user with admin privileges (can set role_id)"""
        obj_data = jsonable_encoder(obj_in)
        pass_value = obj_data.pop('password')
        db_obj = Users(hashed_password=get_password_hash(pass_value), **obj_data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_multi_by_role(self, db: Session, *, role_id: int, skip: int = 0, limit: int = 100) -> List[Users]:
        """Get users by specific role (Admin only)"""
        return db.query(Users).filter(Users.role_id == role_id).offset(skip).limit(limit).all()

    def get_all_active_users(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Users]:
        """Get all active users (Admin only)"""
        return db.query(Users).filter(Users.is_active == True).offset(skip).limit(limit).all()

    def get_all_inactive_users(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Users]:
        """Get all inactive users (Admin only)"""
        return db.query(Users).filter(Users.is_active == False).offset(skip).limit(limit).all()

    def deactivate_user(self, db: Session, *, user_id: int) -> Optional[Users]:
        """Deactivate a user (Admin only)"""
        user = self.get_by_id(db, id=user_id)
        if user:
            user.is_active = False
            db.commit()
            db.refresh(user)
        return user

    def activate_user(self, db: Session, *, user_id: int) -> Optional[Users]:
        """Activate a user (Admin only)"""
        user = self.get_by_id(db, id=user_id)
        if user:
            user.is_active = True
            db.commit()
            db.refresh(user)
        return user

    # --- Client Methods --- #
    def register_client(self, db: Session, *, obj_in: UsersRegister) -> Users:
        """Register a new client user with default client role"""
        obj_data = jsonable_encoder(obj_in)
        pass_value = obj_data.pop('password')
        
        # Set default role for client (assuming role_id 2 is for clients)
        db_obj = Users(
            hashed_password=get_password_hash(pass_value),
            role_id=2,  # Default client role
            is_active=True,  # Auto-activate clients
            **obj_data
        )
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update_client_profile(self, db: Session, *, db_obj: Users, obj_in: UsersProfileUpdate) -> Users:
        """Update client profile (limited fields)"""
        obj_data = jsonable_encoder(obj_in, exclude_unset=True)
        
        for field in obj_data:
            if hasattr(db_obj, field):
                setattr(db_obj, field, obj_data[field])
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_client_by_id(self, db: Session, *, user_id: int) -> Optional[Users]:
        """Get client user by ID (only active clients)"""
        return db.query(Users).filter(
            and_(
                Users.id == user_id,
                Users.is_active == True,
                Users.role_id == 2  # Only clients
            )
        ).first()

    def get_active_clients(self, db: Session, *, skip: int = 0, limit: int = 100) -> List[Users]:
        """Get all active clients"""
        return db.query(Users).filter(
            and_(
                Users.is_active == True,
                Users.role_id == 2  # Only clients
            )
        ).offset(skip).limit(limit).all()

    def change_password(self, db: Session, *, user: Users, new_password: str) -> Users:
        """Change user password"""
        user.hashed_password = get_password_hash(new_password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    # --- Utility Methods --- #
    def get_count_by_role(self, db: Session, *, role_id: int) -> int:
        """Count users by role"""
        return db.query(Users).filter(Users.role_id == role_id).count()

    def get_count_active_users(self, db: Session) -> int:
        """Count all active users"""
        return db.query(Users).filter(Users.is_active == True).count()

    def email_exists(self, db: Session, *, email: str) -> bool:
        """Check if email already exists"""
        return db.query(Users).filter(Users.email == email).first() is not None

    def get_multi_where_array(self, db: Session, *, relations: List = [], skip: int = 0, limit: int = 100, where: List = []) -> List[Users]:
        """Get users with relations and where conditions"""
        # Implementation for complex queries with relations and conditions
        query = db.query(Users)
        
        # Add relations (joins)
        for relation in relations:
            if hasattr(Users, relation):
                query = query.join(getattr(Users, relation))
        
        # Add where conditions
        for condition in where:
            if len(condition) == 3:
                field, operator, value = condition
                if hasattr(Users, field):
                    if operator == "==":
                        query = query.filter(getattr(Users, field) == value)
                    elif operator == "!=":
                        query = query.filter(getattr(Users, field) != value)
                    # Add more operators as needed
        
        return query.offset(skip).limit(limit).all()

    def get_count_where_array(self, db: Session, *, where: List = []) -> int:
        """Count users with where conditions"""
        query = db.query(Users)
        
        for condition in where:
            if len(condition) == 3:
                field, operator, value = condition
                if hasattr(Users, field):
                    if operator == "==":
                        query = query.filter(getattr(Users, field) == value)
                    elif operator == "!=":
                        query = query.filter(getattr(Users, field) != value)
        
        return query.count()


users = CRUDUsers(Users)

# begin #
# ---write your code here--- #
# end #