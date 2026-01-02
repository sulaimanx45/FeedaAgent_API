from fastapi import FastAPI,HTTPException
from config import FEEDA_AGENTS,FEEDA_APPS,FEEDA_GPTS
import requests

app=FastAPI()

def filtered(items, type, category):
    filtered_data=[]
    for item in items:
        if type in ["agents", "apps"]:
            data = {
                'title': item.get('title'),
                'category': item.get('category') or [],
                'description': item.get('short_text'),
                'image': item.get('image'),
                'site_url': item.get('')
            }
        elif type == "gpts":
            data = {
                'title': item.get('gpt_title'),
                'category': [item.get('gpts_category')] if item.get('gpts_category') else [],
                'description': item.get('gpt_descp'),
                'image': item.get('gpt_logo_image'),
                'site_url': item.get('gpt_site_url')
            }
        
        if category:
            if category in data['category']:
                filtered_data.append(data)
        else:
            filtered_data.append(data)

    if not category:
        return filtered_data[:7]

    return filtered_data

@app.get('/')
def check():
    return {'message':'server working'}

@app.get("/feeda")
def feeda(type: str,q: str = None,category: str = None):
    
    if type == "agents":
        response = requests.get(FEEDA_AGENTS)
    elif type == "apps":
        response = requests.get(FEEDA_APPS)
    elif type == "gpts":
        response = requests.get(FEEDA_GPTS)
        
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Failed to fetch Feeda data")

    items = response.json()
    results= filtered(items,type=type,category=category)
    return results