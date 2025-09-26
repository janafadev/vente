# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from sqlalchemy.orm import Session
from typing import Any, Dict
import pytest
from datetime import datetime, date, time, timedelta
import uuid
import random
"""Tests for CRUD operations on Users model."""


def test_create_users(db: Session):
    """Test create operation for Users."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='I2xpH',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='tHyLg',
        last_name='JScQ2',
        email='Wjgr0@qcsvb.com',
        password='d2QZJ',
        address='zEMcSfNjEiCNk9N8dayguMhL4yqwLvnA6YjVj',
        phone='Ao2BL',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Assertions
    assert users.id is not None
    assert users.first_name == users_data.first_name
    assert users.last_name == users_data.last_name
    assert users.email == users_data.email
    assert users.address == users_data.address
    assert users.phone == users_data.phone
    assert users.role_id == users_data.role_id
    assert users.is_active == users_data.is_active


def test_update_users(db: Session):
    """Test update operation for Users."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='TCo75',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='K1KiK',
        last_name='TJJ2u',
        email='kVCe7@ml84y.com',
        password='fbb5Y',
        address='j0PlYGASJgVlLNtw9CGpvqx5eex5LlNauwz4P4YAhl1',
        phone='Ibf7W',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    first_name_value = users.first_name
    last_name_value = users.last_name
    email_value = users.email
    address_value = users.address
    phone_value = users.phone
    is_active_value = users.is_active
    update_data = schemas.UsersUpdate(**{
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in [] and isinstance(v, datetime) else
           (date.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in [] and isinstance(v, date) else
           ((datetime.strptime(v, '%H:%M:%S') + timedelta(hours=1)).time().strftime('%H:%M:%S')) if k in [] and isinstance(v, str) else
           ((datetime.combine(date.today(), v) + timedelta(hours=1)).time()) if k in [] and isinstance(v, time) else
           f'updated_{v}'
        for k, v in users_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_users = crud.users.update(db=db, db_obj=users, obj_in=update_data)

    # Assertions
    assert updated_users.id == users.id
    assert updated_users.first_name != first_name_value
    assert updated_users.last_name != last_name_value
    assert updated_users.email != email_value
    assert updated_users.address != address_value
    assert updated_users.phone != phone_value
    assert updated_users.is_active != is_active_value


def test_get_users(db: Session):
    """Test get operation for Users."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='fM9cT',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='zTaSo',
        last_name='riNg7',
        email='jkh37@kazj7.com',
        password='XvC4v',
        address='rHQl9Wd8Xm5XFefURuM49EdgepYdskdgyfA8yMHqVW9j0BfK6ywHy3g6SNY3pHHYvXh',
        phone='AgAq3',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Get all records
    records = crud.users.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == users.id for r in records)


def test_get_by_id_users(db: Session):
    """Test get_by_id operation for Users."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='dvGZ4',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='KVNxX',
        last_name='fraiR',
        email='sneZd@5yqmr.com',
        password='PYls7',
        address='a8',
        phone='slzkf',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Get by ID
    retrieved_users = crud.users.get(db=db, id=users.id)

    # Assertions
    assert retrieved_users is not None
    assert retrieved_users.id == users.id
    assert retrieved_users.first_name == users.first_name
    assert retrieved_users.last_name == users.last_name
    assert retrieved_users.email == users.email
    assert retrieved_users.address == users.address
    assert retrieved_users.phone == users.phone
    assert retrieved_users.role_id == users.role_id
    assert retrieved_users.is_active == users.is_active


def test_delete_users(db: Session):
    """Test delete operation for Users."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='hyJwS',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='XEj0L',
        last_name='wpC3W',
        email='N5nUJ@ti6w9.com',
        password='Tv5aE',
        address='Ip7u8NN84yw1nrrJaWkTH7kLCVOm7nH35EToVOaKE33FBJi4UpvP4NfLPjFLXNhsNUneKaYNPX',
        phone='NpZCl',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Delete record
    deleted_users = crud.users.remove(db=db, id=users.id)

    # Assertions
    assert deleted_users is not None
    assert deleted_users.id == users.id

    # Verify deletion
    assert crud.users.get(db=db, id=users.id) is None

# begin #
# ---write your code here--- #
# end #
