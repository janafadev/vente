# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_roles_api(client, db):
    """Create Roles via API."""
    # Auth setup
    user_data = {
        'email': 'WNgZh@0y8ji.com',
        'password': 'CwAdr',
        'address': 'E0faMfAqqlTJRVR8XZf5aV3pTpjtsLtwWA258SCg3lOFUKAxjzS0DDzNofx5HV1LwMCEGxzQEmy',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    roles_data = {
        'name': 'Xp6sl',
    }

    resp = client.post('/api/v1/roles/', json=roles_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['name'] == roles_data['name']


def test_update_roles_api(client, db):
    """Update Roles via API."""
    # Auth setup
    user_data = {
        'email': 'GEiVo@sgwog.com',
        'password': '5n9tk',
        'address': '86GND8ABOkTWO0LwBSmPudc0oBbZ5B5RSyXyOQxmBdu',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    roles_data = {
        'name': 'ziL3X',
    }

    # Precompute enum values for update
    enum_values_map = {}
    resp_c = client.post('/api/v1/roles/', json=roles_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_c.status_code == status.HTTP_200_OK
    created = resp_c.json()
    fk_fields = []
    update_data = {
        k: (not v) if isinstance(v, bool) else
           (v + 1) if isinstance(v, (int, float)) else
           random.choice([val['value'] for val in enum_values_map.get(k, []) if val != v]) if k in enum_values_map else
           (datetime.fromisoformat(v) + timedelta(days=1)).isoformat() if k in [] else
           (datetime.strptime(v, '%H:%M:%S').time().replace(hour=(datetime.strptime(v, '%H:%M:%S').hour + 1)%24).strftime('%H:%M:%S')) if k in [] else
           f'updated_{v}'
        for k, v in roles_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/roles/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['name'] == update_data['name']


def test_get_roles_api(client, db):
    """Get Roles via API."""
    # Auth setup
    user_data = {
        'email': 'leeJL@dpr1n.com',
        'password': 'qljo0',
        'address': 'F1eKAluFB6R0Hf',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    roles_data = {
        'name': 'JfXKM',
    }

    client.post('/api/v1/roles/', json=roles_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/roles/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_roles_api(client, db):
    """Get_by_id Roles via API."""
    # Auth setup
    user_data = {
        'email': 'CuDD0@oxgdo.com',
        'password': 'pyCqL',
        'address': '34Y4ikE8',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    roles_data = {
        'name': 'h4OpZ',
    }

    resp_c = client.post('/api/v1/roles/', json=roles_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/roles/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_roles_api(client, db):
    """Delete Roles via API."""
    # Auth setup
    user_data = {
        'email': 'xN1wm@9issw.com',
        'password': 'PfXEM',
        'address': 'g0XA6cpI6CDHZ3wubdg71Y3tMBO8uGMjHTxx14B8TIn7aOcFbmo',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    roles_data = {
        'name': 'PlaYi',
    }

    resp_c = client.post('/api/v1/roles/', json=roles_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/roles/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Roles deleted successfully'
    resp_chk = client.get(f'/api/v1/roles/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
