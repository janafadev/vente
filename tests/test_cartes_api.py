# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_cartes_api(client, db):
    """Create Cartes via API."""
    # Auth setup
    user_data = {
        'email': 'Kl1ow@mpdb5.com',
        'password': 'zDSi7',
        'address': '8a55SI2QuLkk1em23wkGrlYZvPBpSnqF7alieLqoNit7GiNptzKXZXlrqWjm7wMqzr3HJvnZ0IZ7mb5jVF9f',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='kTpjr',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='XSQlT',
        last_name='wvLuy',
        email='3cERY@c2fbu.com',
        password='cg0Cw',
        address='Lv28Y9RAkdcVndg2rT2Kq4t9gWnHRmByv6yOvYU59lEX2Y4ivaJyMc4TIudwpYeUaeMTMMycq7QjQvMTk35xOBgf6C0cWxLBaHh',
        phone='1QdgH',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='xyIgs',
        description='CmRYFWxPKCqQKonY250r17bwg6CPHDqN7XPXPaXnHtcl5RhdHwOvoYXu25rRcvZrww6vyeOqsgdMZv8pb8ff5yzDcZ8W3PiYadnB',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='LV9Wg',
        email='uH71H@zfxrj.com',
        address='GrL34Q7iOtSCQJ2ZHxp5mvQR5cYzreN6yLxY0AqAnGsimvtXTAHtJkn9utsvbeMCLwj48gSBvjKIzaHJDK2P',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='Cis2F',
        description='',
        price='WukEZ',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=0,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    cartes_data = {
        'user_id': users.id,
        'product_id': products.id,
        'quantity': 17,
    }

    resp = client.post('/api/v1/cartes/', json=cartes_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['user_id'] == cartes_data['user_id']
    assert created['product_id'] == cartes_data['product_id']
    assert created['quantity'] == cartes_data['quantity']


def test_update_cartes_api(client, db):
    """Update Cartes via API."""
    # Auth setup
    user_data = {
        'email': 'hUDvE@gimcb.com',
        'password': 'Eih1Z',
        'address': 'uzWdL3JDg8cEfcNoKzsNlqsY8nJmas4jFZ9HOoFLnxCVlVebGm2wUAUS24Byn4bG2n1W1HFLMfpoWjrXMEOUp',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='jjRKC',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='f5Aab',
        last_name='ESDPN',
        email='lCsGF@a7doj.com',
        password='CymrD',
        address='usE4lKhurAK2faiIXtddJmfiqHdI99c6737T9u1ahurASqquE',
        phone='0T7Wj',
        role_id=roles.id,
        is_active=False,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='tSOyy',
        description='eNNshcU9i25IfmHt3UhshOPSkOiwyNSGcS2BLKXwgm9WNHlYPk3Ag4sR7XsknKiLg',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='BjVgT',
        email='mGc1u@xzxxk.com',
        address='oTQxzLjBIFPTlagfVD',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='qaSWU',
        description='jIHSK11egYnyXVRxyQ',
        price='pF0qH',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=3,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    cartes_data = {
        'user_id': users.id,
        'product_id': products.id,
        'quantity': 1,
    }

    # Precompute enum values for update
    enum_values_map = {}
    resp_c = client.post('/api/v1/cartes/', json=cartes_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_c.status_code == status.HTTP_200_OK
    created = resp_c.json()
    fk_fields = ['user_id', 'product_id']
    update_data = {
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] else
           (datetime.strptime(v, '%H:%M:%S').time().replace(hour=(datetime.strptime(v, '%H:%M:%S').hour + 1)%24).strftime('%H:%M:%S')) if k in [] else
           f'updated_{v}'
        for k, v in cartes_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/cartes/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['quantity'] == update_data['quantity']


def test_get_cartes_api(client, db):
    """Get Cartes via API."""
    # Auth setup
    user_data = {
        'email': 'WHhNP@kob9z.com',
        'password': 'zVeEQ',
        'address': 'L927yzW7jR97t8p3XJMFzkPdxAuvV3BzYzO63RgRTTCjbAZKGMH3TJWKJq4oup1HVBe2bpUPu6y1ms4W3Xv',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='VKhG0',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='rVS07',
        last_name='dFnnh',
        email='DR6LZ@wfjvg.com',
        password='eMdjw',
        address='aIZbZbqKnOhr63PKMtJ01Bf1nvMlnycLMeKwpWuXOE1hGy',
        phone='gx9Tc',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='RuKtm',
        description='EMBOL00x6kUV86jPjlYleITaTPAki8JX',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='Vy0qY',
        email='7dV8v@wlvb0.com',
        address='B9LH1UCnWXojUvGcP5h1GncIij3o06H8tKIcp8Gim8127oDQxuuFH7aR62IoEuny8JfgenzH1FFBiZ4voIpBW',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='zKf41',
        description='si1w0TGpEu4LSTL4dKIeGylbsVlkXeAI',
        price='edpjM',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=10,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    cartes_data = {
        'user_id': users.id,
        'product_id': products.id,
        'quantity': 3,
    }

    client.post('/api/v1/cartes/', json=cartes_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/cartes/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_cartes_api(client, db):
    """Get_by_id Cartes via API."""
    # Auth setup
    user_data = {
        'email': 'Sa1kF@y2zkh.com',
        'password': 'iTegX',
        'address': '6uOzPjMU7R8syPxoO1a6pJRtjWkR',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='gIifB',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='LVChv',
        last_name='OIuZb',
        email='nXrCd@y11qj.com',
        password='0ubl6',
        address='vk18BO8oSZsmxz4P89cBmiRXzsbKAuoG3c0Qy1T1vBViomJNquMLfzqblFgl1OmyOgemhrfSsmBZEkRsD1j9sbZVsdmx8Gr',
        phone='uClva',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='kxACm',
        description='Ucqu2aGFnYXECc9pQf1WP8PYvnbf3ggH2ILwPB9k8mGJmOG63fOqeOLojDpg7rMYiJ9QoIH57x6ndYPROg',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='VqJto',
        email='UZyDw@rfscr.com',
        address='d08AQsyZcuC0MpdyzLde9qy',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='LOCTR',
        description='SaZ92XZNe3TSK3XguwQyeUOHCa7tIhbTHmUob4CPta5dR3nv2g',
        price='jJI7X',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=11,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    cartes_data = {
        'user_id': users.id,
        'product_id': products.id,
        'quantity': 16,
    }

    resp_c = client.post('/api/v1/cartes/', json=cartes_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/cartes/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_cartes_api(client, db):
    """Delete Cartes via API."""
    # Auth setup
    user_data = {
        'email': 'cD7Nx@nn3ik.com',
        'password': 'nJEss',
        'address': 'ZWXPWiDHLBCCmQvmVvQ6gWb',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='hTqxI',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    # Test data for Users
    users_data = schemas.UsersCreate(
        first_name='2nFXA',
        last_name='lQm9e',
        email='03Xo4@0ghxb.com',
        password='CjyWE',
        address='t2QG2NbHNqguhf8TyrVkGnyiQokYx0KYV8iy3kpRKOEysQW2NS3P40kklI8N4oUYjHITJ1LAIxe',
        phone='oqNVp',
        role_id=roles.id,
        is_active=True,
    )

    users = crud.users.create(db=db, obj_in=users_data)

    # Test data for Categories
    categories_data = schemas.CategoriesCreate(
        name='5iHs6',
        description='piCwvRE0JDT4RUoyF8aTShCKA8SAiEUe0w9O9ZUboetVkOA23bTOy6EuvGJ',
    )

    categories = crud.categories.create(db=db, obj_in=categories_data)

    # Test data for Suppliers
    suppliers_data = schemas.SuppliersCreate(
        contact_name='8FWVO',
        email='ZpSOB@txet2.com',
        address='kzawxGkfJwhbcjZwSJEbA2gHd0lD9x0JORKFkxhY7tGi9gvYhYpgsbeC6ncf1M2hWlengxst0sGMT9Nkildmzgqo',
        user_id=users.id,
    )

    suppliers = crud.suppliers.create(db=db, obj_in=suppliers_data)

    # Test data for Products
    products_data = schemas.ProductsCreate(
        name='tNHjr',
        description='miiDIaEid69FVXjMBopifGO3cPuBdNigRFcWgShj8wudeB0tPPe9ZXdSmfn1jSskH3GpERkhhIi9S3PgJRzcoy',
        price='DKKyz',
        categories_id=categories.id,
        supplier_id=suppliers.id,
        stock=3,
    )

    products = crud.products.create(db=db, obj_in=products_data)

    cartes_data = {
        'user_id': users.id,
        'product_id': products.id,
        'quantity': 17,
    }

    resp_c = client.post('/api/v1/cartes/', json=cartes_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/cartes/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Cartes deleted successfully'
    resp_chk = client.get(f'/api/v1/cartes/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
