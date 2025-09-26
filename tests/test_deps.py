# begin #
# ---write your code here--- #
# end #

# Auto-generated tests for app.api.deps (model: Users)
from fastapi import HTTPException
from jose import jwt
from app.api.deps import get_current_user, get_current_active_user, get_current_active_superuser
from app.core import security
from app.models import Users


def test_get_current_user(db, client):
    # Create a test user
    user_data = {
        "email": 'testcurent@example.com',
        "hashed_password": security.get_password_hash('testpassword'),
        "address": 'tlZE7f2psi1duZwOFGO3mku',
    }
    user = Users(**user_data)
    db.add(user)
    db.commit()
    db.refresh(user)

    # Generate a token for the user
    token = security.create_access_token(sub={"id": str(user.id), "email": user.email})

    # Test get_current_user
    current_user = get_current_user(db=db, token=token)
    assert current_user.email == user.email


def test_get_current_active_user(db, client):
    # Create a test user
    user_data = {
        "email": 'testactive@example.com',
        "hashed_password": security.get_password_hash('testpassword'),
        "address": 'WEbqKM1Y65pxZ6Wos6B6xKf2BrIfOq2UUeTO8MGgQuAfmNCreqdbkalaUnoY7eECVGY9u7dLVWruza',
        "is_active": True,
    }
    user = Users(**user_data)
    db.add(user)
    db.commit()
    db.refresh(user)

    # Generate a token for the user
    token = security.create_access_token(sub={"id": str(user.id), "email": user.email})

    # Test get_current_active_user
    current_user = get_current_active_user(current_user=user)
    assert current_user.is_active



# def test_get_current_active_superuser(db, client):
#     # Skipped: your Users model has no 'is_superuser' field.
#     pass


# begin #
# ---write your code here--- #
# end #
