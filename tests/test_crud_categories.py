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
"""Tests for CRUD operations on Categories model."""


def test_create_categories(db: Session):
    """Test create operation for Categories."""
    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='bfsX5',
        description='Z67IVpV18fOmV2SmO6DSqwaZi5',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Assertions
    assert categories.id is not None
    assert categories.name == categories_data.name
    assert categories.description == categories_data.description


def test_update_categories(db: Session):
    """Test update operation for Categories."""
    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='Z4ttH',
        description='50jaxGbZni85IGR5oZv58kBV8GzpNJJ',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    name_value = categories.name
    description_value = categories.description
    update_data = schemas.CategoriesUpdate(**{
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
        for k, v in categories_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_categories = crud.categories.update(db=db, db_obj=categories, obj_in=update_data)

    # Assertions
    assert updated_categories.id == categories.id
    assert updated_categories.name != name_value
    assert updated_categories.description != description_value


def test_get_categories(db: Session):
    """Test get operation for Categories."""
    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='vtYK6',
        description='VOciXfmMAq3Pxe4cQ8NAyfGoVRuC7LCRODtjaxhGcMZmvp8YFJVwUe6hdnbtM4Mtahacq',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Get all records
    records = crud.categories.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == categories.id for r in records)


def test_get_by_id_categories(db: Session):
    """Test get_by_id operation for Categories."""
    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='WUzX9',
        description='OCiRrw1VcMnMK',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Get by ID
    retrieved_categories = crud.categories.get(db=db, id=categories.id)

    # Assertions
    assert retrieved_categories is not None
    assert retrieved_categories.id == categories.id
    assert retrieved_categories.name == categories.name
    assert retrieved_categories.description == categories.description


def test_delete_categories(db: Session):
    """Test delete operation for Categories."""
    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='l3BSa',
        description='ib4tAB',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Delete record
    deleted_categories = crud.categories.remove(db=db, id=categories.id)

    # Assertions
    assert deleted_categories is not None
    assert deleted_categories.id == categories.id

    # Verify deletion
    assert crud.categories.get(db=db, id=categories.id) is None

# begin #
# ---write your code here--- #
# end #
