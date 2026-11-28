from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='healthy'
def test_metadata_accepted(): r=client.post('/metadata',json={'filename':'clip.mp4','size_bytes':1024,'mime_type':'video/mp4'});assert r.status_code==200 and r.json()['validation']=='accepted'
def test_metadata_rejects_mime(): assert client.post('/metadata',json={'filename':'x','size_bytes':2,'mime_type':'application/x-exe'}).status_code==415
def test_recommendation_cold_start(): r=client.post('/recommendations',json={'history':[],'catalog':[{'id':'1','genre':'Sci-Fi','popularity':3}]});assert r.json()['fallback']=='popular' and len(r.json()['items'])==1
def test_recommendation_avoids_seen(): r=client.post('/recommendations',json={'history':[{'content_id':'1','genre':'Drama','minutes_watched':20}],'catalog':[{'id':'1','genre':'Drama','popularity':1},{'id':'2','genre':'Drama','popularity':2}]});assert [x['id'] for x in r.json()['items']]==['2']
