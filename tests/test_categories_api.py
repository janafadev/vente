# begin #
# ---write your code here--- #
# end #

from fastapi import status
from app import crud, schemas
from datetime import datetime, timedelta
import random
from app.core import security


def test_create_categories_api(client, db):
    """Create Categories via API."""
    # Auth setup
    user_data = {
        'email': 'gwtiT@zuxvx.com',
        'password': 'cmO1X',
        'address': 'wiXmlIyjbCAh402OjPDSO9dKoMq3o6xZn',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    categories_data = {
        'name': 'gNaRS',
        'description': '8K',
    }

    resp = client.post('/api/v1/categories/', json=categories_data, headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == status.HTTP_200_OK, resp.text
    created = resp.json()
    assert created['id'] is not None
    assert created['name'] == categories_data['name']
    assert created['description'] == categories_data['description']


def test_update_categories_api(client, db):
    """Update Categories via API."""
    # Auth setup
    user_data = {
        'email': 'oowFO@lbtsy.com',
        'password': '2QRwr',
        'address': 'BvzPLsY37OSExpP5NdZ0x9kMFch2OufH83tu5zXyb46RkypR1MxHuD',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    categories_data = {
        'name': 'zn8Gg',
        'description': 'WopR57MalFpmSZiBl3P9XOTdZVMDhvB1ffR7dnzYNCwAUfzeZHWM999bXSO8xVGrsUjAO7mmPPLoqAx1r1BB',
    }

    # Precompute enum values for update
    enum_values_map = {}
    resp_c = client.post('/api/v1/categories/', json=categories_data, headers={"Authorization": f"Bearer {token}"})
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
        for k, v in categories_data.items()
        if k not in ('id', 'hashed_password') and k not in fk_fields and isinstance(v, dict) == False
    }
    resp_u = client.put(f'/api/v1/categories/{created["id"]}', json=update_data, headers={"Authorization": f"Bearer {token}"})
    assert resp_u.status_code == status.HTTP_200_OK
    updated = resp_u.json()
    assert updated['id'] == created['id']
    assert updated['name'] == update_data['name']
    assert updated['description'] == update_data['description']


def test_get_categories_api(client, db):
    """Get Categories via API."""
    # Auth setup
    user_data = {
        'email': '7rRbq@ip0vo.com',
        'password': 'OhhdE',
        'address': 'I6b8eTEux7bQSkzJB5mNENWlJYt4koGiKu9f1JzUXfi3P07J2JgwbGq1IIEvyT5HoPiLyDb3LpAgWAo',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    categories_data = {
        'name': 'lQO4n',
        'description': 'jTF8IKd',
    }

    client.post('/api/v1/categories/', json=categories_data, headers={"Authorization": f"Bearer {token}"})
    resp_g = client.get('/api/v1/categories/', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    items = resp_g.json()['data']
    assert any(item.get('id') for item in items)


def test_get_by_id_categories_api(client, db):
    """Get_by_id Categories via API."""
    # Auth setup
    user_data = {
        'email': '3fAwl@orx3x.com',
        'password': 'IqUC3',
        'address': 'VwMWcB1WfishD8ana2zTFT4Mu',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    categories_data = {
        'name': 'Atjmy',
        'description': 'yjMtpHgLJkiD14QpzkzrOuilzx4Udcakdn51huU8WHILIHnGJgfgViSoqFcaFrop0fEIsvZe1tbwYwd6Hvx4mWb7u2Q0q6R5yiPg',
    }

    resp_c = client.post('/api/v1/categories/', json=categories_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_g = client.get(f'/api/v1/categories/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_g.status_code == status.HTTP_200_OK
    retrieved = resp_g.json()
    assert retrieved['id'] == created['id']


def test_delete_categories_api(client, db):
    """Delete Categories via API."""
    # Auth setup
    user_data = {
        'email': 'aK45A@ojpis.com',
        'password': 'M0chc',
        'address': 'tztr9ZGni7wO23TVIL3BlyViGzk2YBbvKD246jkmubwqNGc6QfRk86RspYBNwISeHidoFPHABt',
    }
    user = crud.users.create(db, obj_in=schemas.UsersCreate(**user_data))
    db.commit()
    token = security.create_access_token(sub={'id': str(user.id), 'email': user.email})

    categories_data = {
        'name': 'fdozw',
        'description': '16jv',
    }

    resp_c = client.post('/api/v1/categories/', json=categories_data, headers={"Authorization": f"Bearer {token}"})
    created = resp_c.json()
    resp_d = client.delete(f'/api/v1/categories/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_d.status_code == status.HTTP_200_OK
    deleted = resp_d.json()
    assert deleted['msg'] == 'Categories deleted successfully'
    resp_chk = client.get(f'/api/v1/categories/{created["id"]}', headers={"Authorization": f"Bearer {token}"})
    assert resp_chk.status_code == status.HTTP_404_NOT_FOUND

# begin #
# ---write your code here--- #
# end #
