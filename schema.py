from pydantic import BaseModel, HttpUrl

class UrlRequest(BaseModel):
    long_url: HttpUrl
    
class UrlResponse(BaseModel):
    short_url: str