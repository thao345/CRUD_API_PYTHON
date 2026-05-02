

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import ngoai_ngu
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from datetime import datetime

class NgoaiNguCreate(BaseModel):
    ma: str = Field(..., min_length=1, max_length=3)
    ten: str = Field(..., min_length=1, max_length=100)
    user: str = Field(..., min_length=1, max_length=50)
    time: datetime
    
class NgoaiNguUpdate(BaseModel):
    ten: str
    user: str
    time: datetime


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

# load UI
@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/ngoaingu")
def get_all():
    return ngoai_ngu.get_all()


# @app.post("/ngoaingu")
# def create(ma: str, ten: str, user: str, time: str):
#     # convert format
#     time = datetime.fromisoformat(time)
#     ngoai_ngu.insert(ma, ten, user, time)
#     return {"msg": "insert ok"}
@app.post("/ngoaingu")
def create(data: NgoaiNguCreate):
    # print(data)  #  xem có nhận data từ frontend được không
    ngoai_ngu.insert(
        data.ma,
        data.ten,
        data.user,
        data.time
    )
    return {"msg": "insert ok"}

# @app.put("/ngoaingu/{ma}")
# def update(ma: str, ten: str, user: str, time: str):
#     # convert format
#     time = datetime.fromisoformat(time)
#     ngoai_ngu.update(ma, ten, user, time)
#     return {"msg": "update ok"}
@app.put("/ngoaingu/{ma}")
def update(ma: str, data: NgoaiNguUpdate):
    ngoai_ngu.update(ma, data.ten, data.user, data.time)
    return {"msg": "update ok"}


@app.delete("/ngoaingu/{ma}")
def delete(ma: str):
    ngoai_ngu.delete(ma)
    return {"msg": "delete ok"}

# uvicorn api:app --reload