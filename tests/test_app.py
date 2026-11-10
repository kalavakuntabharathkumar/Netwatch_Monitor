from app import create_app
from models import db,Device
def test_health():
 app=create_app({'TESTING':True,'SQLALCHEMY_DATABASE_URI':'sqlite://'});client=app.test_client();assert client.get('/api/health').json['status']=='ok'
def test_devices_endpoint_empty():
 app=create_app({'TESTING':True,'SQLALCHEMY_DATABASE_URI':'sqlite://'});
 with app.app_context():db.create_all()
 assert app.test_client().get('/api/devices').json==[]
def test_device_record():
 app=create_app({'TESTING':True,'SQLALCHEMY_DATABASE_URI':'sqlite://'});
 with app.app_context():db.create_all();d=Device(name='test',host='127.0.0.1');db.session.add(d);db.session.commit();assert Device.query.count()==1
