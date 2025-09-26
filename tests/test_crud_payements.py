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
"""Tests for CRUD operations on Payements model."""


def test_create_payements(db: Session):
    """Test create operation for Payements."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='nmUio',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='Tn8f0',
        last_name='4xEoz',
        email='f31xY@mvre0.com',
        password='STyUf',
        address='ThYBT7I10nfCeAIWNj68UtdDTSUrJzbSsGKlXAvvAQweboJcNXp1El67uyPgGFDeudZLqOR1vfxokkgoj6QvF1cK9pDZ',
        phone='O6Hmw',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.178281',
        status='E76O2',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Payements
    payements_data = schemas.PayementsCreate(
        order_id=orders.id,
        amount='jEzeS',
        payement_method='Nt4rN',
        status='preparing',
    )

    payements = crud.payements.create(db=db, obj_in=payements_data)

    # Assertions
    assert payements.id is not None
    assert payements.order_id == payements_data.order_id
    assert payements.amount == payements_data.amount
    assert payements.payement_method == payements_data.payement_method
    assert payements.status == payements_data.status


def test_update_payements(db: Session):
    """Test update operation for Payements."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='yRqF0',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='ELQyV',
        last_name='WG3om',
        email='0UGiW@8lbm4.com',
        password='g7ogN',
        address='Orvhms82aAtRnd5mACKjem26vd1JxJCyrcGN3CLp6SjJdNaRIAwi96',
        phone='qYbv8',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.178473',
        status='OeAbO',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Payements
    payements_data = schemas.PayementsCreate(
        order_id=orders.id,
        amount='MDi3m',
        payement_method='FvDMX',
        status='shipped',
    )

    payements = crud.payements.create(db=db, obj_in=payements_data)

    # Precompute enum values for update
    enum_values_map = {}
    enum_values_map['status'] = [{'key': 'preparing', 'value': 'preparing'}, {'key': 'shipped', 'value': 'shipped'}, {'key': 'delivered', 'value': 'delivered'}]
    # Update data
    amount_value = payements.amount
    payement_method_value = payements.payement_method
    status_value = payements.status
    update_data = schemas.PayementsUpdate(**{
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
        for k, v in payements_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_payements = crud.payements.update(db=db, db_obj=payements, obj_in=update_data)

    # Assertions
    assert updated_payements.id == payements.id
    assert updated_payements.amount != amount_value
    assert updated_payements.payement_method != payement_method_value
    assert updated_payements.status != status_value


def test_get_payements(db: Session):
    """Test get operation for Payements."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='FgxIg',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='tWSAb',
        last_name='gLpXX',
        email='5yhbw@snjfq.com',
        password='o077C',
        address='2ODPSkFcSjbLHPEKJYQ5XnI1b3zMssFFEWU1xRWE6tjivZqhbhUus',
        phone='bHxQe',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.178690',
        status='yI3Pt',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Payements
    payements_data = schemas.PayementsCreate(
        order_id=orders.id,
        amount='5GINU',
        payement_method='C0pjz',
        status='preparing',
    )

    payements = crud.payements.create(db=db, obj_in=payements_data)

    # Get all records
    records = crud.payements.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == payements.id for r in records)


def test_get_by_id_payements(db: Session):
    """Test get_by_id operation for Payements."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='dlaGZ',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='R7pfn',
        last_name='5u0R0',
        email='yAtqm@ltcwe.com',
        password='PBM1N',
        address='HPgfDClzEYb',
        phone='4KAbP',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.178853',
        status='UIhjG',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Payements
    payements_data = schemas.PayementsCreate(
        order_id=orders.id,
        amount='kBlJL',
        payement_method='2HVQQ',
        status='preparing',
    )

    payements = crud.payements.create(db=db, obj_in=payements_data)

    # Get by ID
    retrieved_payements = crud.payements.get(db=db, id=payements.id)

    # Assertions
    assert retrieved_payements is not None
    assert retrieved_payements.id == payements.id
    assert retrieved_payements.order_id == payements.order_id
    assert retrieved_payements.amount == payements.amount
    assert retrieved_payements.payement_method == payements.payement_method
    assert retrieved_payements.status == payements.status


def test_delete_payements(db: Session):
    """Test delete operation for Payements."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='gasMf',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='4x4im',
        last_name='YhwPX',
        email='KKKJs@o7rjf.com',
        password='Lc4nY',
        address='IfKhfqNKrX50aFaxw9vAPR',
        phone='vemnD',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.179024',
        status='Uwqj4',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Payements
    payements_data = schemas.PayementsCreate(
        order_id=orders.id,
        amount='G5lWi',
        payement_method='sJoN7',
        status='shipped',
    )

    payements = crud.payements.create(db=db, obj_in=payements_data)

    # Delete record
    deleted_payements = crud.payements.remove(db=db, id=payements.id)

    # Assertions
    assert deleted_payements is not None
    assert deleted_payements.id == payements.id

    # Verify deletion
    assert crud.payements.get(db=db, id=payements.id) is None

# begin #
# ---write your code here--- #
# end #
