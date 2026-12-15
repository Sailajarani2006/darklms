from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI(title="LearnFlow LMS API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Item(BaseModel):
    id: int
    title: str
    category: str
    meta: str = ""

db_items: List[Item] = [
    Item(id=1, title="Full-Stack React & FastAPI Bootcamp", category="Engineering", meta="12 Modules · 85% Complete")
]

@app.get("/health")
def health():
    return {"status": "ok", "app": "LearnFlow LMS"}

@app.get("/api/items", response_model=List[Item])
def list_items():
    return db_items

@app.post("/api/items", response_model=Item)
def create_item(item: Item):
    db_items.append(item)
    return item

@app.delete("/api/items/{item_id}")
def delete_item(item_id: int):
    global db_items
    before = len(db_items)
    db_items = [i for i in db_items if i.id != item_id]
    if len(db_items) == before:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": item_id}