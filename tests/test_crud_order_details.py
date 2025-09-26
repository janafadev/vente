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
"""Tests for CRUD operations on OrderDetails model."""


def test_create_order_details(db: Session):
    """Test create operation for OrderDetails."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='bHblI',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='EeV3J',
        last_name='vSlyK',
        email='fWp9H@kbtpp.com',
        password='BLH8U',
        address='RSh',
        phone='LJreP',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.180425',
        status='5A2zT',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='Rc4QH',
        description='cfAPMwlXkbVX3rxGtq2TmGSSnYbQLuPKNdAy6DX',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='URJFq',
        email='cUw3D@fdbvo.com',
        address='XOPzVsqZBZ3GPjFQ719OWk8yt1eo1CSqLvaPwQJ7sLWRHEofXeKwz5NgPgncjLWvLmgHtqLeGvyakUmE',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='wbO6G',
        description='ds4i27wwVEl7hT5XswHWy',
        price='SIz7R',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=18,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for OrderDetails
    order_details_data = schemas.OrderDetailsCreate(
        order_id=orders.id,
        product_id=products.id,
        quantity=5,
        unit_price='RttAP',
    )

    order_details = crud.order_details.create(db=db, obj_in=order_details_data)

    # Assertions
    assert order_details.id is not None
    assert order_details.order_id == order_details_data.order_id
    assert order_details.product_id == order_details_data.product_id
    assert order_details.quantity == order_details_data.quantity
    assert order_details.unit_price == order_details_data.unit_price


def test_update_order_details(db: Session):
    """Test update operation for OrderDetails."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='Gzody',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='AWjQC',
        last_name='oNDzt',
        email='KP3k7@wynxp.com',
        password='Cd1ah',
        address='mRQQoepctAyBjp3',
        phone='pe9ZO',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.181230',
        status='4kpWH',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='DL3pK',
        description='mTCkhpRXmaLuitkRdNtfC2SPu11BLqK2TXwqx7PNpaznxYZdQYa8cOgx5GVtA64GzBlhHa45KDKIdS3yaMl',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='RJxaN',
        email='bSYbq@ngvjd.com',
        address='6e087FUuILpcskzD8Zk07H9d6y1BHUg2Tl71am1kQhrTY8ATYIXt',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='pgwK9',
        description='f5uyAcwSJUDQgMnL4',
        price='ah3bt',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=14,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for OrderDetails
    order_details_data = schemas.OrderDetailsCreate(
        order_id=orders.id,
        product_id=products.id,
        quantity=6,
        unit_price='VrPG8',
    )

    order_details = crud.order_details.create(db=db, obj_in=order_details_data)

    # Precompute enum values for update
    enum_values_map = {}
    # Update data
    quantity_value = order_details.quantity
    unit_price_value = order_details.unit_price
    update_data = schemas.OrderDetailsUpdate(**{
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
        for k, v in order_details_data.dict().items()
        if k not in ('id', 'hashed_password') and isinstance(v, dict) == False
    })
    updated_order_details = crud.order_details.update(db=db, db_obj=order_details, obj_in=update_data)

    # Assertions
    assert updated_order_details.id == order_details.id
    assert updated_order_details.quantity != quantity_value
    assert updated_order_details.unit_price != unit_price_value


def test_get_order_details(db: Session):
    """Test get operation for OrderDetails."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='ajzGC',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='ENX1h',
        last_name='4poJ2',
        email='eIlT4@kcfxe.com',
        password='lVs7L',
        address='90OhNvU8hvyuNsWG4e21cIatHOVABL2RV5mPo6m2xHN7p77mh6ElOazEwy7ngDJNO7wwARsx2TQHM3cxOMXeFI',
        phone='ICjgl',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.181886',
        status='G1MHQ',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='yU1sI',
        description='DSDEb1dPgH5AY6cqW5XNx3cdf2vP6Qz0SL2VfuK0ffLSgK',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='VLBMF',
        email='Q6agj@xjiad.com',
        address='W',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='s4lgZ',
        description='7w8UF30KI8X0IdHtWFdbeJtlnXOU5a2pjpbPeV08uLUTij3u7cvAm7BQ27eIggY3ow49KVjsbkhBo1OXGmaGpBgpKvN',
        price='57YSL',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=19,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for OrderDetails
    order_details_data = schemas.OrderDetailsCreate(
        order_id=orders.id,
        product_id=products.id,
        quantity=2,
        unit_price='rfy54',
    )

    order_details = crud.order_details.create(db=db, obj_in=order_details_data)

    # Get all records
    records = crud.order_details.get_multi_where_array(db=db)

    # Assertions
    assert len(records) > 0
    assert any(r.id == order_details.id for r in records)


def test_get_by_id_order_details(db: Session):
    """Test get_by_id operation for OrderDetails."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='dFrKE',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='fBjZi',
        last_name='iTMYk',
        email='W612K@buyoe.com',
        password='2TZ6f',
        address='S2XB62xhig5',
        phone='p4kii',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.182286',
        status='fDsiS',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='tya9I',
        description='rwey4i3V82zbLKs4pl1HbtL0bIJcYt84D56I8yr5A9EnXYhvZirIpjeifIfIajoCJCN60MN53pzuKSPuTgnKPF528o',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='QTf0Y',
        email='3HVSg@ndfwf.com',
        address='KLLvOeGA0ApOvtnXoDHyUiU9TMTAcaCFdudEDhjRyzNL0YIvsIEQ9Hi1JZBlWbF2',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='YwGzW',
        description='B13fzCQuHRwjfEnQlsaauQDbiqY',
        price='roQBu',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=4,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for OrderDetails
    order_details_data = schemas.OrderDetailsCreate(
        order_id=orders.id,
        product_id=products.id,
        quantity=12,
        unit_price='083uQ',
    )

    order_details = crud.order_details.create(db=db, obj_in=order_details_data)

    # Get by ID
    retrieved_order_details = crud.order_details.get(db=db, id=order_details.id)

    # Assertions
    assert retrieved_order_details is not None
    assert retrieved_order_details.id == order_details.id
    assert retrieved_order_details.order_id == order_details.order_id
    assert retrieved_order_details.product_id == order_details.product_id
    assert retrieved_order_details.quantity == order_details.quantity
    assert retrieved_order_details.unit_price == order_details.unit_price


def test_delete_order_details(db: Session):
    """Test delete operation for OrderDetails."""
    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='UiJa6',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='xssVv',
        last_name='CoNLl',
        email='IbqAV@lyuyb.com',
        password='AyD70',
        address='yPRhnStjYHwM8oqWLfsBaofIe86DiQGrdRD6i1iXVwlGJLKcioiSK4ChO',
        phone='wl3aH',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.182686',
        status='b0NTV',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='JAI6f',
        description='QrVlMMVV5GQOjb3qVG9NdezhqozK75tOdkytulOvqoQaSXsrJtkLdAEVaObbaCYlUlCGSHInY',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='rtZ3R',
        email='Cto8q@f4afr.com',
        address='hqlmhIQg4OhaVOPOfMy1pgRp8zLhruB8Vd7o7Ugvtv69rqipUo3kBnJetKEdgd4xqB',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='BVcUq',
        description='aBTKAs3wbDK',
        price='INkd5',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=3,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    # Test data for OrderDetails
    order_details_data = schemas.OrderDetailsCreate(
        order_id=orders.id,
        product_id=products.id,
        quantity=2,
        unit_price='8d2Dd',
    )

    order_details = crud.order_details.create(db=db, obj_in=order_details_data)

    # Delete record
    deleted_order_details = crud.order_details.remove(db=db, id=order_details.id)

    # Assertions
    assert deleted_order_details is not None
    assert deleted_order_details.id == order_details.id

    # Verify deletion
    assert crud.order_details.get(db=db, id=order_details.id) is None

# begin #
# ---write your code here--- #
# end #
