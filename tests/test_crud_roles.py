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
"""Tests for CRUD operations on Roles model."""


def test_create_roles(db: Session):
    """Test create operation for Roles."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='pjWD8',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Assertions
    assert roles.id is not None
    assert roles.name == roles_data.name


def test_update_roles(db: Session):
    """Test update operation for Roles."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='cPWsB',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    name_value = roles.name
    update_data = schemas.RolesUpdate(**{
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
        for k, v in roles_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_roles = crud.roles.update(db=db, db_obj=roles, obj_in=update_data)

    # Assertions
    assert updated_roles.id == roles.id
    assert updated_roles.name != name_value


def test_get_roles(db: Session):
    """Test get operation for Roles."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='6fw3W',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Get all records
    records = crud.roles.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == roles.id for r in records)


def test_get_by_id_roles(db: Session):
    """Test get_by_id operation for Roles."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='hPKpR',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Get by ID
    retrieved_roles = crud.roles.get(db=db, id=roles.id)

    # Assertions
    assert retrieved_roles is not None
    assert retrieved_roles.id == roles.id
    assert retrieved_roles.name == roles.name


def test_delete_roles(db: Session):
    """Test delete operation for Roles."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='WyId2',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Delete record
    deleted_roles = crud.roles.remove(db=db, id=roles.id)

    # Assertions
    assert deleted_roles is not None
    assert deleted_roles.id == roles.id

    # Verify deletion
    assert crud.roles.get(db=db, id=roles.id) is None

# begin #
# ---write your code here--- #
# end #
