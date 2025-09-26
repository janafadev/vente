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
"""Tests for CRUD operations on Cartes model."""


def test_create_cartes(db: Session):
    """Test create operation for Cartes."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='kfVRB',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='MI09s',
        last_name='htYZS',
        email='uvTya@7gske.com',
        password='mhMhG',
        address='uNbEGYd8XtsoQGyGSy89d2c9BzSl4V0ordZQGhgRb',
        phone='Rcus4',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='lfw4H',
        description='LlC4F4IG8jSvMWsgJIv3gJz04eigmQZiz',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='RMuhV',
        email='nWOTF@k8reb.com',
        address='n9j4lxR97GsezRWfK9eDr',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='njMLQ',
        description='FnjLeHB0eNGArFAClXdW7kQSrWhFkYL3jCzfShZv',
        price='jY5H1',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=3,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for Cartes
    cartes_data = schemas.CartesCreate(
        user_id=users.id,
        product_id=products.id,
        quantity=20,
    )

    cartes = crud.cartes.create(db=db, obj_in=cartes_data)

    # Assertions
    assert cartes.id is not None
    assert cartes.user_id == cartes_data.user_id
    assert cartes.product_id == cartes_data.product_id
    assert cartes.quantity == cartes_data.quantity


def test_update_cartes(db: Session):
    """Test update operation for Cartes."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='W0f1N',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='Qq8oL',
        last_name='XqU3V',
        email='thrf2@3cck8.com',
        password='FVJig',
        address='x2dngEyzvB',
        phone='0C5C1',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='9H1jK',
        description='eEaeQSZW8JwOifGROvVa6llbIAs3lFkCmN',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='t84uF',
        email='trGpD@oqfhu.com',
        address='CuBCpcw6ValPfS9a8JT85FXekisoPgbwZ0xDU4kGia9WCBfBFv725n4js9',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='tVTnC',
        description='H3wjBcOnwElyTMjZIg308bpFktIwKcsCejAHH3ACDeUOOPLkvvSmePSO5qh2tHo46OB',
        price='3WCkB',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=12,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for Cartes
    cartes_data = schemas.CartesCreate(
        user_id=users.id,
        product_id=products.id,
        quantity=7,
    )

    cartes = crud.cartes.create(db=db, obj_in=cartes_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    quantity_value = cartes.quantity
    update_data = schemas.CartesUpdate(**{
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
        for k, v in cartes_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_cartes = crud.cartes.update(db=db, db_obj=cartes, obj_in=update_data)

    # Assertions
    assert updated_cartes.id == cartes.id
    assert updated_cartes.quantity != quantity_value


def test_get_cartes(db: Session):
    """Test get operation for Cartes."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='II11D',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='NtkI6',
        last_name='PlLlC',
        email='9ezpC@m6jjw.com',
        password='zFzKH',
        address='6MwBYSX5o22C3RcMJ4SruMX9Upblsw',
        phone='aGcVt',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='OxFJe',
        description='RZa0EuyfpevihhO5cmT5UaldNdq8u5MhPd0MtoK1JIuVhlJ6Rx1OVVZ7fSCYyZULRkhxquYSBmGokS3SRbAhplgbe3',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='10Edl',
        email='JEjC5@ekg3p.com',
        address='xPTuXivJilU7QDCKchSHvVIV7BgjPlKsKnBheFEADgXGWsNEKDpLtIKiKLNgL4mZ',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='0aIYS',
        description='Bl3LPFXZmU7xOhHmpHUtSyvOwlqrgilOduMH6NE4xdRICoQHQ8wamwWUtAGnMh4SDirRjN0osbMReYg050GE',
        price='DxXcy',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=18,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for Cartes
    cartes_data = schemas.CartesCreate(
        user_id=users.id,
        product_id=products.id,
        quantity=18,
    )

    cartes = crud.cartes.create(db=db, obj_in=cartes_data)

    # Get all records
    records = crud.cartes.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == cartes.id for r in records)


def test_get_by_id_cartes(db: Session):
    """Test get_by_id operation for Cartes."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='VjdZl',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='ZS63K',
        last_name='CdEEl',
        email='gjOZp@y9c5b.com',
        password='7GIli',
        address='NZKmmKo1TFljXZ4XUzNk8BrekgPBWYN6hfTZPJm5mCaWKyAJSRhBSlM8QI0OvzuAuxS9Bovd9hvr64l',
        phone='PTdBx',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='eCsjf',
        description='y9ZWx59NbVOHrxcgsCKUJ30YS9Ly5pgjZEedZ0j8f3rvn7jFhBk',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='Ccp3T',
        email='jXh15@yn4y0.com',
        address='x8CeYNFBVoYnWlYgEsrFnmvkyhNQb9Oqhiy29WZcshL8F9hK1Xbdda9VJ2WiAskfvsmFozpdwMM',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='zrS9t',
        description='uBvzuVmicBTGGrtfs93qXAS4h0EJapVvJj5qwEv',
        price='T5bER',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=13,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for Cartes
    cartes_data = schemas.CartesCreate(
        user_id=users.id,
        product_id=products.id,
        quantity=19,
    )

    cartes = crud.cartes.create(db=db, obj_in=cartes_data)

    # Get by ID
    retrieved_cartes = crud.cartes.get(db=db, id=cartes.id)

    # Assertions
    assert retrieved_cartes is not None
    assert retrieved_cartes.id == cartes.id
    assert retrieved_cartes.user_id == cartes.user_id
    assert retrieved_cartes.product_id == cartes.product_id
    assert retrieved_cartes.quantity == cartes.quantity


def test_delete_cartes(db: Session):
    """Test delete operation for Cartes."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='zDc3J',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='qF79o',
        last_name='r791r',
        email='m5GrP@4hoig.com',
        password='q8rHc',
        address='JvaqVOxSYqoRjIu2ViwZBnmUoAEr7DHTQ6zMxECEzMZciOfIpbhybO2CTM4VVqBh3xtubsGuYHdMs6yuyb',
        phone='T0jyY',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='siFak',
        description='O4HbJJ94AFcsNK7TCiGm0hFWxlCWM86IwspRJGZN2',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='jsq46',
        email='iOfQA@sjjzw.com',
        address='zsw9qODqXk09dcrVQ79PP1qJZIfOi3kRzQlnC02',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='YOCcW',
        description='PeNBJMb1H6ZM64VGAu3B1ScMG8gKq0MSUheSOYnKFrgEQTsDgSUVInfLM6O3jAcJ7CXuijWT7m',
        price='ig7Eh',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=9,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for Cartes
    cartes_data = schemas.CartesCreate(
        user_id=users.id,
        product_id=products.id,
        quantity=11,
    )

    cartes = crud.cartes.create(db=db, obj_in=cartes_data)

    # Delete record
    deleted_cartes = crud.cartes.remove(db=db, id=cartes.id)

    # Assertions
    assert deleted_cartes is not None
    assert deleted_cartes.id == cartes.id

    # Verify deletion
    assert crud.cartes.get(db=db, id=cartes.id) is None

# begin #
# ---write your code here--- #
# end #
