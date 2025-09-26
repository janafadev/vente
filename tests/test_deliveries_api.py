# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_deliveries_api(client, db):
    """Create Deliveries via API."""
    # Auth setup
    user_data = {
        'email': '1khxz@lfj2q.com',
        'password': 'EGjcz',
        'address': 'C2nLsD4UL3aOmkXvySL37NT40qB6zTUsx',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='YjETo',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='aPDdx',
        last_name='ReLmi',
        email='1VTVO@xr5xo.com',
        password='nO5rf',
        address='LnPhCcsh6jmHBRXRdAOhLydhcdfdjTeXUsrO8l',
        phone='eBLTj',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.208444',
        status='LWucF',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    deliveries_data = {
        'order_id': orders.id,
        'deliverie_address': 'HFWFuhPg',
        'status': 'cancelled',
        'shipping_date': '2025-09-21T16:26:02.208526',
        'delivery_date': '2025-09-21T16:26:02.208534',
    }

    resp = client.post('/api/v1/deliveries/', json=deliveries_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['order_id'] == deliveries_data['order_id']
    assert created['deliverie_address'] == deliveries_data['deliverie_address']
    assert created['status'] == deliveries_data['status']


def test_update_deliveries_api(client, db):
    """Update Deliveries via API."""
    # Auth setup
    user_data = {
        'email': 'ok4b6@4hrbo.com',
        'password': '6SLtK',
        'address': 'WvU8iwkp7crgfrziYoOuCihm5bVoh76zTBTp1k9ERTsjz4KI9cTnZ',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='ym3RI',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='WcHhK',
        last_name='6HlLj',
        email='EiRhG@2lnuj.com',
        password='QD7HQ',
        address='Qn4ftMk6S4VqaHUDCEuUW4Z3wvbGxgOZZt54eGAQTXXGZxKafxTZmGEtlXW7Ey9HchlXAnprDAjRIBNV2zv6Qk',
        phone='O0vjy',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.208997',
        status='Yvb6X',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    deliveries_data = {
        'order_id': orders.id,
        'deliverie_address': 'tzMdoVROveRg2o9BgIA6XEZUZjWyLIhFKZsfwLEE3sFlilgMyjcLZksRg',
        'status': 'pending',
        'shipping_date': '2025-09-21T16:26:02.209069',
        'delivery_date': '2025-09-21T16:26:02.209077',
    }

    # Precompute enum values for update
    enum_values_map = {}
    enum_values_map['status'] = [{'key': 'pending', 'value': 'pending'}, {'key': 'cancelled', 'value': 'cancelled'}, {'key': 'completed', 'value': 'completed'}]
    resp_c = client.post('/api/v1/deliveries/', json=deliveries_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_c.status_code == status.HTTP_200_OK
    created = resp_c.json()
    fk_fields = ['order_id']
    update_data = {
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in ['shipping_date', 'delivery_date'] else
           (datetime.strptime(v, '%H:%M:%S').time().replace(hour=(datetime.strptime(v, '%H:%M:%S').hour + 1)%24).strftime('%H:%M:%S')) if k in [] else
           f'updated_{v}'
        for k, v in deliveries_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/deliveries/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['deliverie_address'] == update_data['deliverie_address']
    assert updated['status'] == update_data['status']
    assert updated['shipping_date'] == update_data['shipping_date']
    assert updated['delivery_date'] == update_data['delivery_date']


def test_get_deliveries_api(client, db):
    """Get Deliveries via API."""
    # Auth setup
    user_data = {
        'email': 'Rv48w@4d7zd.com',
        'password': 'ksNbj',
        'address': 'I',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='xQ0V0',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='UaYem',
        last_name='MSoI8',
        email='ap5xf@u1o3r.com',
        password='g0NNi',
        address='vhyql2ZmieXhN2rk0G8kX0K2pQai3QxQiLOLSHhbVyE5IqdipItEPZJbO',
        phone='Fc7xg',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.209442',
        status='ZhmCF',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    deliveries_data = {
        'order_id': orders.id,
        'deliverie_address': 'ZBkeVzhYyFqbuuZ8Lf202eGH3kw20uBjO03NIQNOpDLdUmnRXvzJnFC5xxn1WfzaKSo0OLo0tDRPM',
        'status': 'completed',
        'shipping_date': '2025-09-21T16:26:02.209547',
        'delivery_date': '2025-09-21T16:26:02.209559',
    }

    client.post('/api/v1/deliveries/', json=deliveries_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/deliveries/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_deliveries_api(client, db):
    """Get_by_id Deliveries via API."""
    # Auth setup
    user_data = {
        'email': 'htgDi@gnxb6.com',
        'password': 'fVKUx',
        'address': 'J8eYCXCSxfVhbYpQtOGpWRsM8TMLKQAAutlCGwKsJXLRw4MsCsIXZJMySkjdokaQoSl41zYfj8lMpOLLMdojvmoBZAj',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='9GZQo',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='jlUSN',
        last_name='tqkyN',
        email='2JpNg@nkqof.com',
        password='qcIc4',
        address='Zla178g15yAGhw',
        phone='5JwmV',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.209798',
        status='ReSrs',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    deliveries_data = {
        'order_id': orders.id,
        'deliverie_address': 'qYWOfu3QI8K51JyxcoPbnAKDQb5l7s4IlMt9Gd4qPqAzoCqtZ1e96az7QCHLUkjeXU3jPyS2ct1',
        'status': 'pending',
        'shipping_date': '2025-09-21T16:26:02.209848',
        'delivery_date': '2025-09-21T16:26:02.209853',
    }

    resp_c = client.post('/api/v1/deliveries/', json=deliveries_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/deliveries/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_deliveries_api(client, db):
    """Delete Deliveries via API."""
    # Auth setup
    user_data = {
        'email': 'lshtL@nauzd.com',
        'password': 'ambN9',
        'address': '5cqW8OHGQfJ5U3Xd09STWFhlXLTeKAkE6Fs2kAHZcr38wkfCXBT99Z5kyUgiqoOZRli7Q6UwkFSf7EziMp99Wy',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='qwBXm',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='sqk3u',
        last_name='O9Myv',
        email='qA2CM@qmowa.com',
        password='5aW43',
        address='JIw72aBZ3djKLvwD0K33ZlzXTtXM',
        phone='kmONd',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Orders
    orders_data = schemas.OrdersCreate(
        user_id=users.id,
        order_date='2025-09-21T16:26:02.210053',
        status='hdgKk',
    )

    orders = crud.orders.create(db=db, obj_in=orders_data)

    deliveries_data = {
        'order_id': orders.id,
        'deliverie_address': '1ssEjA8ag7NPAjy4J5hHNtJ1hYk8OYuVdmqr6tMbwtguJRLrUfbGHXGlsaEHH0PLaqLeAJ6Bae0T0YlrIrAIPcvPoq9oykkJr',
        'status': 'cancelled',
        'shipping_date': '2025-09-21T16:26:02.210109',
        'delivery_date': '2025-09-21T16:26:02.210117',
    }

    resp_c = client.post('/api/v1/deliveries/', json=deliveries_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/deliveries/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Deliveries deleted successfully'
    resp_chk = client.get(f'/api/v1/deliveries/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
