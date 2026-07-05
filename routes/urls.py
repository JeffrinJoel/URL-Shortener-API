from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from database import get_db
from models import Url
from schema import UrlRequest, UrlResponse
from datetime import datetime
import string
import random

router = APIRouter()

def id_generator(size = 6, chars = string.ascii_letters + string.digits):
        return ''.join(random.choice(chars)for _ in range(size))

@router.post("/shorten")
def url_shortener(data: UrlRequest, db: Session = Depends(get_db)):
    generatedRandomString = id_generator()
    while(db.query(Url).filter(Url.shortened_url == generatedRandomString).first()):
        generatedRandomString = id_generator()
    new_url = Url(shortened_url = generatedRandomString, long_url = str(data.long_url), created_at = datetime.now())
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    return UrlResponse(short_url= "http://127.0.0.1:8000/" + generatedRandomString)
    
@router.get("/{short_code}")
def shortcode(short_code: str, db: Session = Depends(get_db)):
    shortenedurl = db.query(Url).filter(Url.shortened_url == short_code).first()
    if shortenedurl:
        return RedirectResponse(shortenedurl.long_url)
    else:
        raise HTTPException(status_code=404, detail="Url is not present")