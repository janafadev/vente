# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_users_api(client, db):
    """Create Users via API."""
    # Auth setup
    user_data = {
        'email': 'fimJ1@bt3ci.com',
        'password': 'zfkED',
        'address': 'GEw4UXbtFkvnnGzuQFediSIBLVUezPNJDQ',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='Utiqa',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    users_data = {
        'first_name': 'rHsAl',
        'last_name': 'A2lXm',
        'email': 'a8UOM@vhfya.com',
        'password': 'Qccnx',
        'address': 'nbPP4R8pFxRNyMpT4pX4f4iHvrnx3bVfN0xOwEJr0Tgslahn4ZaRVXQr7iKiTZYHIpZ4lq907fQF85w4O2BUdr1QVUM',
        'phone': 'BQAns',
        'role_id': roles.id,
        'is_active': True,
    }

    resp = client.post('/api/v1/users/', json=users_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['first_name'] == users_data['first_name']
    assert created['last_name'] == users_data['last_name']
    assert created['email'] == users_data['email']
    assert created['address'] == users_data['address']
    assert created['phone'] == users_data['phone']
    assert created['role_id'] == users_data['role_id']
    assert created['is_active'] == users_data['is_active']


def test_update_users_api(client, db):
    """Update Users via API."""
    # Auth setup
    user_data = {
        'email': 'x2djE@br1wo.com',
        'password': 'fDD86',
        'address': 'a4R6FYp5WrXXvtXbcDZ9YcMOMooP',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='BgK0k',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    users_data = {
        'first_name': 'vn7Jc',
        'last_name': 'hLUS3',
        'email': 'FtbzR@n6uq6.com',
        'password': 'qo7zQ',
        'address': 'bayFQ82BYICcGYkdWzc6oItiH7RdF5Af2ibcVVBD9PTBdRQFaCleEHusnfHkHvyk0TWbMl',
        'phone': 'OtJmB',
        'role_id': roles.id,
        'is_active': False,
    }

    # Precompute enum values for update
    enum_values_map = {}
    resp_c = client.post('/api/v1/users/', json=users_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_c.status_code == status.HTTP_200_OK
    created = resp_c.json()
    fk_fields = ['role_id']
    update_data = {
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] else
           (datetime.strptime(v, '%H:%M:%S').time().replace(hour=(datetime.strptime(v, '%H:%M:%S').hour + 1)%24).strftime('%H:%M:%S')) if k in [] else
           f'updated_{v}'
        for k, v in users_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/users/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['first_name'] == update_data['first_name']
    assert updated['last_name'] == update_data['last_name']
    assert updated['email'] == update_data['email']
    assert updated['address'] == update_data['address']
    assert updated['phone'] == update_data['phone']
    assert updated['is_active'] == update_data['is_active']


def test_get_users_api(client, db):
    """Get Users via API."""
    # Auth setup
    user_data = {
        'email': 'hiID0@0yumh.com',
        'password': 'mzNfa',
        'address': 'v769LoF2xdscjTNKaSTf8GdJDzYzwG3zJ5Hb6zTYg44KGtLO3pagr',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='mw54E',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    users_data = {
        'first_name': 'fY3qj',
        'last_name': '6R5DE',
        'email': 'OE1rF@f9dxz.com',
        'password': 'h9qk3',
        'address': 'EyutZ8jPhRlr80wbaF8OjLpCIhRp6IThaRB4nmqns2zzBFXMctCx911GH0rB3yYE4Whetza5t',
        'phone': 'Dkmth',
        'role_id': roles.id,
        'is_active': False,
    }

    client.post('/api/v1/users/', json=users_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/users/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_users_api(client, db):
    """Get_by_id Users via API."""
    # Auth setup
    user_data = {
        'email': 'gwvxj@oll2q.com',
        'password': 'C8QFa',
        'address': 'RP5LIqOSIsJaX3WQ7QZdAnSsmYXLtaiX64icDazxkmXYR0yjLvgM87s4LD',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='yEZXp',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    users_data = {
        'first_name': 'kR8nF',
        'last_name': 'zCRX7',
        'email': 'oSA60@ekunt.com',
        'password': 'IDBvv',
        'address': 'apLhaAmTjvkD8yCW0jlcfkBUR8w79sPJBSaXFPGtpv80iX',
        'phone': 'D1KkP',
        'role_id': roles.id,
        'is_active': False,
    }

    resp_c = client.post('/api/v1/users/', json=users_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/users/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_users_api(client, db):
    """Delete Users via API."""
    # Auth setup
    user_data = {
        'email': 'LKj2d@7lroe.com',
        'password': 'RzPIA',
        'address': 'JTQP5Gl61YZhNQXaEXsXakuV6w0am',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    # Test data for Roles
    roles_data = schemas.RolesCreate(
        name='vyrhN',
    )

    roles = crud.roles.create(db=db, obj_in=roles_data)

    users_data = {
        'first_name': 'YA3Mh',
        'last_name': 'RfH6Q',
        'email': 'LKsys@7irzo.com',
        'password': 'easaC',
        'address': 'X3X8SAOREZbBFlsyrziw4I2FCp8YftwNIfXX7P6fhKDaPZ3xRbRAJMQmESeuo',
        'phone': '7nNgs',
        'role_id': roles.id,
        'is_active': False,
    }

    resp_c = client.post('/api/v1/users/', json=users_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/users/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Users deleted successfully'
    resp_chk = client.get(f'/api/v1/users/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
