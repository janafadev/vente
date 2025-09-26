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
"""Tests for CRUD operations on Deliveries model."""


def test_create_deliveries(db: Session):
    """Test create operation for Deliveries."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='nFiDj',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='RCtP1',
        last_name='eupQG',
        email='sedlw@ehqik.com',
        password='adXHe',
        address='wMpDlIBEilHCcfFzyk2fUD9hqvIzdz',
        phone='GvdUq',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.175965',
        status='V605n',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Deliveries
    deliveries_data = schemas.DeliveriesCreate(
        order_id=orders.id,
        deliverie_address='75460snIpLuqA9y2NzFD',
        status='pending',
        shipping_date='2025-09-21T16:26:02.176010',
        delivery_date='2025-09-21T16:26:02.176016',
    )

    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_data)

    # Assertions
    assert deliveries.id is not None
    assert deliveries.order_id == deliveries_data.order_id
    assert deliveries.deliverie_address == deliveries_data.deliverie_address
    assert deliveries.status == deliveries_data.status
    assert deliveries.shipping_date == deliveries_data.shipping_date
    assert deliveries.delivery_date == deliveries_data.delivery_date


def test_update_deliveries(db: Session):
    """Test update operation for Deliveries."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='Qu9jN',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='KqkG1',
        last_name='y5I4p',
        email='gQRAj@ukrw6.com',
        password='OPCnD',
        address='WwhhSgDGliyYTZkhu5jEfxQqGzHlH9twyT',
        phone='fxhGu',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.176091',
        status='8hhV2',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Deliveries
    deliveries_data = schemas.DeliveriesCreate(
        order_id=orders.id,
        deliverie_address='cCQqHDjNd3tzX7hnecHoJWpeLD6qNapzSU4A45YzLdBDSl',
        status='pending',
        shipping_date='2025-09-21T16:26:02.176125',
        delivery_date='2025-09-21T16:26:02.176130',
    )

    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_data)

    # Precompute enum values for update
    enum_values_map = {}
    enum_values_map['status'] = [{'key': 'pending', 'value': 'pending'}, {'key': 'cancelled', 'value': 'cancelled'}, {'key': 'completed', 'value': 'completed'}]
    # Update data
    deliverie_address_value = deliveries.deliverie_address
    status_value = deliveries.status
    shipping_date_value = deliveries.shipping_date
    delivery_date_value = deliveries.delivery_date
    update_data = schemas.DeliveriesUpdate(**{
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in ['shipping_date', 'delivery_date'] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in ['shipping_date', 'delivery_date'] and isinstance(v, datetime) else
           (date.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in [] and isinstance(v, date) else
           ((datetime.strptime(v, '%H:%M:%S') + timedelta(hours=1)).time().strftime('%H:%M:%S')) if k in [] and isinstance(v, str) else
           ((datetime.combine(date.today(), v) + timedelta(hours=1)).time()) if k in [] and isinstance(v, time) else
           f'updated_{v}'
        for k, v in deliveries_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_deliveries = crud.deliveries.update(db=db, db_obj=deliveries, obj_in=update_data)

    # Assertions
    assert updated_deliveries.id == deliveries.id
    assert updated_deliveries.deliverie_address != deliverie_address_value
    assert updated_deliveries.status != status_value
    assert updated_deliveries.shipping_date.date() != shipping_date_value.date()
    assert updated_deliveries.delivery_date.date() != delivery_date_value.date()


def test_get_deliveries(db: Session):
    """Test get operation for Deliveries."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='iS6BQ',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='vsnrv',
        last_name='xLamB',
        email='e49pI@rtkfy.com',
        password='uyRYx',
        address='y2ar6uZRNysf1sEldtRIuaEPoclsi6vRNdH4uDB7kPiLecNXeh25PzPGaPCuSsMEXYU0SEKijJ8bzDTMXfhm',
        phone='eGTfn',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.176658',
        status='gq13r',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Deliveries
    deliveries_data = schemas.DeliveriesCreate(
        order_id=orders.id,
        deliverie_address='h8YHNtF1suNNCkyuXPNmuNuqhK2aCAFE3jVpJVTdKdVVLmQ',
        status='cancelled',
        shipping_date='2025-09-21T16:26:02.176771',
        delivery_date='2025-09-21T16:26:02.176782',
    )

    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_data)

    # Get all records
    records = crud.deliveries.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == deliveries.id for r in records)


def test_get_by_id_deliveries(db: Session):
    """Test get_by_id operation for Deliveries."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='bs4sJ',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='JiyVm',
        last_name='oLYqu',
        email='vPBEk@vqe7m.com',
        password='JjUZw',
        address='pBFiK1bZvFsUxpVNP3Y0sEYLGPRRZwUrPDFJ1xaFawKBv9URv8nbFc7TVKfTf1I2Ob',
        phone='E5XRI',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.176999',
        status='tqER8',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Deliveries
    deliveries_data = schemas.DeliveriesCreate(
        order_id=orders.id,
        deliverie_address='vwBeRnfDmgoKgWqNaopqspfTtf6F01XmNBwBOgVq0N9mpHCIm8YsEAX9yLlzlYUJl0wtteFpT1KglGzJen6Xe',
        status='pending',
        shipping_date='2025-09-21T16:26:02.177076',
        delivery_date='2025-09-21T16:26:02.177086',
    )

    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_data)

    # Get by ID
    retrieved_deliveries = crud.deliveries.get(db=db, id=deliveries.id)

    # Assertions
    assert retrieved_deliveries is not None
    assert retrieved_deliveries.id == deliveries.id
    assert retrieved_deliveries.order_id == deliveries.order_id
    assert retrieved_deliveries.deliverie_address == deliveries.deliverie_address
    assert retrieved_deliveries.status == deliveries.status
    assert retrieved_deliveries.shipping_date == deliveries.shipping_date
    assert retrieved_deliveries.delivery_date == deliveries.delivery_date


def test_delete_deliveries(db: Session):
    """Test delete operation for Deliveries."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='x8Hcx',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='kGPlU',
        last_name='t2zLk',
        email='SkOeZ@2hmhb.com',
        password='DjhOw',
        address='YMxNr2wLjgO1oCYLXmyQNJtJ7EVY45H88ViWMl1yQDX7puNEwdt6nabbsZjY7IZEOckqxydO',
        phone='zRnai',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.177280',
        status='1cQna',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Deliveries
    deliveries_data = schemas.DeliveriesCreate(
        order_id=orders.id,
        deliverie_address='',
        status='cancelled',
        shipping_date='2025-09-21T16:26:02.177342',
        delivery_date='2025-09-21T16:26:02.177351',
    )

    deliveries = crud.deliveries.create(db=db, obj_in=deliveries_data)

    # Delete record
    deleted_deliveries = crud.deliveries.remove(db=db, id=deliveries.id)

    # Assertions
    assert deleted_deliveries is not None
    assert deleted_deliveries.id == deliveries.id

    # Verify deletion
    assert crud.deliveries.get(db=db, id=deliveries.id) is None

# begin #
# ---write your code here--- #
# end #
