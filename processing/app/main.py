from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from pathlib import Path
import os, subprocess, json
app=FastAPI(title='StreamSphere Processing',version='1.0.0')
class MediaInput(BaseModel): filename:str=Field(min_length=1,max_length=255); size_bytes:int=Field(ge=0); mime_type:str
class WatchItem(BaseModel): content_id:str; genre:str; minutes_watched:float=Field(ge=0); completed:bool=False
class RecommendationRequest(BaseModel): history:List[WatchItem]=[]; catalog:List[dict]=[]
@app.get('/health')
def health(): return {'status':'healthy','service':'processing'}
@app.post('/metadata')
def metadata(data:MediaInput):
    if data.mime_type not in ('video/mp4','video/webm','image/jpeg','image/png'): raise HTTPException(415,'Unsupported media type')
    return {'filename':data.filename,'size_bytes':data.size_bytes,'mime_type':data.mime_type,'size_mb':round(data.size_bytes/1048576,2),'validation':'accepted'}
@app.post('/thumbnail')
def thumbnail(data:dict):
    filename=data.get('filename','')
    if not filename: raise HTTPException(400,'filename required')
    return {'status':'mock_generated','filename':filename,'thumbnail_path':f'/thumbnails/{Path(filename).stem}.jpg','note':'Thumbnail endpoint is demonstrative; use ffmpeg worker for actual extraction.'}
@app.post('/recommendations')
def recommend(payload:RecommendationRequest):
    seen={x.content_id for x in payload.history}; counts={}
    for item in payload.history: counts[item.genre]=counts.get(item.genre,0)+item.minutes_watched
    ranked=[]
    for c in payload.catalog:
        if c.get('id') in seen: continue
        score=counts.get(c.get('genre',''),0)+float(c.get('popularity',0))
        ranked.append({**c,'score':score,'reason':'Because you watched similar genres' if counts.get(c.get('genre',''),0)>0 else 'Popular pick'})
    ranked.sort(key=lambda x:x['score'],reverse=True)
    return {'items':ranked[:10],'fallback':'popular' if not payload.history else None}
@app.get('/recommendations/{user_id}')
def sample_recommendations(user_id:str): return {'user_id':user_id,'items':[],'fallback':'popular','message':'Pass history and catalog to POST /recommendations for personalized ranking.'}
@app.post('/process')
def process(data:dict):
    file=data.get('path')
    if not file:return {'status':'mock_completed','metadata':{'duration_seconds':0},'note':'No file path provided; simulated job.'}
    if not os.path.exists(file):raise HTTPException(404,'Media file not found')
    try:
        result=subprocess.run(['ffprobe','-v','error','-show_format','-show_streams','-of','json',file],capture_output=True,text=True,timeout=20,check=True)
        meta=json.loads(result.stdout); return {'status':'completed','metadata':meta.get('format',{}),'streams':meta.get('streams',[])}
    except subprocess.TimeoutExpired:raise HTTPException(504,'Media probe timed out')
    except subprocess.CalledProcessError:raise HTTPException(422,'Could not read media metadata')
