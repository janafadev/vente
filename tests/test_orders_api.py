# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_orders_api(client, db):
    """Create Orders via API."""
    # Auth setup
    user_data = {
        'email': 'NM1Nm@u5n63.com',
        'password': 'IuUuT',
        'address': 'QDok9OO9O4g9ZWM1APCELi5owrhg93Xpe5Tknvq8VaVIHTEDOKqgpckxdYmwnnPqutuQ2v9TN58Urq8',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='pOVkg',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='R14XH',
        last_name='iXLEp',
        email='cL2fj@pxi2k.com',
        password='EwK8l',
        address='jLoJ0oVlCu2yUz09riDtLY1gLdeVwk1815Zhc',
        phone='I8TX6',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    orders_data = {
        'user_id': users.id,
        'order_date': '2025-09-21T16:26:02.205724',
        'status': '9gfOc',
    }

    resp = client.post('/api/v1/orders/', json=orders_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['user_id'] == orders_data['user_id']
    assert created['status'] == orders_data['status']


def test_update_orders_api(client, db):
    """Update Orders via API."""
    # Auth setup
    user_data = {
        'email': 'QB0tH@pgdlt.com',
        'password': 'kNpTf',
        'address': '5J8JNL2hg3r4kbPvcwUD1aBXAxcMHSkcVa2OGj9RBE8WF1DMVivZo01NhWD5',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='Lg0Np',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='SfiOs',
        last_name='54oSE',
        email='vTZES@kocji.com',
        password='0Wrbb',
        address='8Hn8cmWHArSnIoQzIRDuAOTGH0P3fEi3X7zjpMh8nTFJLKuERgmy1Syix1zWZXj3NRBmhb3Wkv',
        phone='bndKh',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    orders_data = {
        'user_id': users.id,
        'order_date': '2025-09-21T16:26:02.206013',
        'status': '1KG7g',
    }

    # Precompute enum values for update
    enum_values_map = {}
    resp_c = client.post('/api/v1/orders/', json=orders_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_c.status_code == status.HTTP_200_OK
    created = resp_c.json()
    fk_fields = ['user_id']
    update_data = {
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in ['order_date'] else
           (datetime.strptime(v, '%H:%M:%S').time().replace(hour=(datetime.strptime(v, '%H:%M:%S').hour + 1)%24).strftime('%H:%M:%S')) if k in [] else
           f'updated_{v}'
        for k, v in orders_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/orders/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['order_date'] == update_data['order_date']
    assert updated['status'] == update_data['status']


def test_get_orders_api(client, db):
    """Get Orders via API."""
    # Auth setup
    user_data = {
        'email': '0St3H@bz0ap.com',
        'password': 'xezJ8',
        'address': 'gtEROQf1PRYzoCDW2iaGy',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='VeWeW',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='MVsMH',
        last_name='Isj6g',
        email='TnW1F@oyfuc.com',
        password='ee8Jo',
        address='MzvLwc17q2vFRt7dE5NskYGZhf30mAPzAjcaQPJ35edSgSJVfgIAL5qW0pEpzALko72dUhP3ySfU1xfjqdsQfpCoXhdJ',
        phone='jJyhy',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    orders_data = {
        'user_id': users.id,
        'order_date': '2025-09-21T16:26:02.206657',
        'status': 'cs5fW',
    }

    client.post('/api/v1/orders/', json=orders_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/orders/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_orders_api(client, db):
    """Get_by_id Orders via API."""
    # Auth setup
    user_data = {
        'email': 'CIUau@i6ily.com',
        'password': 'Q9sVm',
        'address': 'XkyxhRKq60JJtG7KCXsynruYya93RiEUczSPliuYExDk2Ah0Jrn18BeyN589p3RC6DTD0X0oVKAXlSHdCNibiF3R3Fp2hVRwL',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='pW6R2',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='YKi3M',
        last_name='gcOhC',
        email='ZUuxs@m8dtz.com',
        password='7hCMA',
        address='WaNHnFsxQjW70mu2rD04T5fPAXaWptBawZIXuxsxisQ4FwZ',
        phone='GBq9Y',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    orders_data = {
        'user_id': users.id,
        'order_date': '2025-09-21T16:26:02.207114',
        'status': 'sXiYm',
    }

    resp_c = client.post('/api/v1/orders/', json=orders_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/orders/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_orders_api(client, db):
    """Delete Orders via API."""
    # Auth setup
    user_data = {
        'email': 'q0Hje@lexo7.com',
        'password': 'WbKXF',
        'address': 'pSX1YBwLq1FA7fRqPVJKTzzkK0l5QjcDMGml9dltOY2Td',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='JKMgm',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='mqyML',
        last_name='MyaCI',
        email='0zJ4b@ofv6h.com',
        password='rdLQK',
        address='uGwYw4vi4Ckg9ZWXJQDW5AH0nhSvx94gop6CfvWwXECEQ773gjYYRW2cWFDbyRMqAmxvPYsvbegUXD7DLHM6zW434sQyV6l9',
        phone='tEHjX',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    orders_data = {
        'user_id': users.id,
        'order_date': '2025-09-21T16:26:02.207578',
        'status': 'uwoa6',
    }

    resp_c = client.post('/api/v1/orders/', json=orders_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/orders/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Orders deleted successfully'
    resp_chk = client.get(f'/api/v1/orders/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
