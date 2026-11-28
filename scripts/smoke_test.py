"""Local smoke check using temporary data; no external model requests."""
import os, sys, secrets, tempfile, contextlib
from pathlib import Path
root = Path(__file__).resolve().parents[1]
os.environ['SECRET_KEY'] = secrets.token_hex(32)
os.environ['JWT_SECRET_KEY'] = secrets.token_hex(32)
with tempfile.TemporaryDirectory(prefix='project-smoke-') as tmp, contextlib.chdir(tmp):
    sys.path.insert(0,str(root))
    os.environ['DATABASE_URL']='sqlite:///'+str(Path(tmp)/'test.db').replace('\\','/')
    from app.main import app
    from app.database import SessionLocal, engine
    from app.models.models import User, Room
    from app.auth import get_password_hash
    from fastapi.testclient import TestClient
    with SessionLocal() as db:
        db.add(User(username='smoke',email='smoke@example.com',hashed_password=get_password_hash('Demo-Smoke-123!'),is_admin=True))
        db.add(Room(name='Demo room',capacity=6,location='Demo',facilities='whiteboard'))
        db.commit()
    c=TestClient(app)
    r=c.post('/token',data={'username':'smoke','password':'Demo-Smoke-123!'})
    assert r.status_code==200,r.text
    headers={'Authorization':'Bearer '+r.json()['access_token']}
    payload={'title':'Test meeting','room_id':1,'start_time':'2030-01-01T10:00:00','end_time':'2030-01-01T11:00:00'}
    r=c.post('/api/meetings/',json=payload,headers=headers)
    assert r.status_code==201,r.text
    assert c.post('/api/meetings/',json=payload,headers=headers).status_code==400
    assert c.post('/api/meetings/',json=payload).status_code==401
    assert c.get('/openapi.json').status_code==200
    c.close();engine.dispose()
    print('PASS: login, booking creation, overlap rejection, unauthenticated write rejection, OpenAPI')
