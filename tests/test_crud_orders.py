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
"""Tests for CRUD operations on Orders model."""


def test_create_orders(db: Session):
    """Test create operation for Orders."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='D4xos',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='9XjjU',
        last_name='XMzm0',
        email='J1R1b@a5ruf.com',
        password='qlcAN',
        address='4sexnAU4iB0M8yYYXU6kygYj',
        phone='3g98O',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.174451',
        status='XgWMZ',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Assertions
    assert orders.id is not None
    assert orders.user_id == orders_data.user_id
    assert orders.order_date == orders_data.order_date
    assert orders.status == orders_data.status


def test_update_orders(db: Session):
    """Test update operation for Orders."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='V4wn3',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='Ed8fS',
        last_name='CVC94',
        email='17RcZ@gehvf.com',
        password='Soccm',
        address='kWMwyDccHb4RmZinVkoGBSM5VfFIi6TCehhAXOxEcfKFR4kwVOvTNj8kJxWznHn',
        phone='3ycK3',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.174708',
        status='kAPeJ',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    order_date_value = orders.order_date
    status_value = orders.status
    update_data = schemas.OrdersUpdate(**{
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in ['order_date'] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in ['order_date'] and isinstance(v, datetime) else
           (date.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] and isinstance(v, str) else
           (v + timedelta(days=1)) if k in [] and isinstance(v, date) else
           ((datetime.strptime(v, '%H:%M:%S') + timedelta(hours=1)).time().strftime('%H:%M:%S')) if k in [] and isinstance(v, str) else
           ((datetime.combine(date.today(), v) + timedelta(hours=1)).time()) if k in [] and isinstance(v, time) else
           f'updated_{v}'
        for k, v in orders_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_orders = crud.orders.update(db=db, db_obj=orders, obj_in=update_data)

    # Assertions
    assert updated_orders.id == orders.id
    assert updated_orders.order_date.date() != order_date_value.date()
    assert updated_orders.status != status_value


def test_get_orders(db: Session):
    """Test get operation for Orders."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='OM0sz',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='IzhhN',
        last_name='6mAj9',
        email='ZhxhE@oevpa.com',
        password='7fmzC',
        address='uPEyuQ78WoLdJmXL1hg71R80QNovqhtfweG1Hl5joP4wBQx92d5tun2',
        phone='qeFbP',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.174949',
        status='w83M3',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Get all records
    records = crud.orders.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == orders.id for r in records)


def test_get_by_id_orders(db: Session):
    """Test get_by_id operation for Orders."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='NnGzc',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='kSWgJ',
        last_name='Buv2i',
        email='Lcc1e@idmvs.com',
        password='Qrjxv',
        address='bdL7wfDxp2MLTvVwavwVIQ7MHidu6mZbXk9TCC21wKsqik36FnCiunskXW4pZ0cUCGQW4pgmD3GT6d9m4qHkoBq8Z8NRuForhY',
        phone='kBd5U',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.175200',
        status='6asE3',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Get by ID
    retrieved_orders = crud.orders.get(db=db, id=orders.id)

    # Assertions
    assert retrieved_orders is not None
    assert retrieved_orders.id == orders.id
    assert retrieved_orders.user_id == orders.user_id
    assert retrieved_orders.order_date == orders.order_date
    assert retrieved_orders.status == orders.status


def test_delete_orders(db: Session):
    """Test delete operation for Orders."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='8mPtA',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='d94jk',
        last_name='QySOz',
        email='YnKrj@s5qsm.com',
        password='4r4Lv',
        address='pnCUuOQuO1CINnbinHfc9SCWbpVs4ulaz7Wx3TpUonKu5odgvETzyP65o98Gm9ecyUgVnk2LZsqPUNVx0CLvLfVRSfP6kuMkPcE',
        phone='1TFaN',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.175360',
        status='5A3bn',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Delete record
    deleted_orders = crud.orders.remove(db=db, id=orders.id)

    # Assertions
    assert deleted_orders is not None
    assert deleted_orders.id == orders.id

    # Verify deletion
    assert crud.orders.get(db=db, id=orders.id) is None

# begin #
# ---write your code here--- #
# end #
