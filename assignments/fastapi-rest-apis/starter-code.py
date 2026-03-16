"""FastAPI starter code for the "Building REST APIs with FastAPI" assignment.

Run this app with:
    uvicorn starter-code:app --reload

Then open:
    http://127.0.0.1:8000/docs

"""

from typing import List, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI REST API Assignment")

# Pydantic models
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    completed: bool = False

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

# In-memory storage (reset each time the server restarts)
items: List[Item] = []
next_id = 1

# Helper
def _find_item(item_id: int) -> Optional[Item]:
    return next((item for item in items if item.id == item_id), None)

@app.get("/items", response_model=List[Item])
def list_items():
    """List all items."""
    return items

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int):
    """Get a single item by ID."""
    item = _find_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@app.post("/items", response_model=Item, status_code=201)
def create_item(item_create: ItemCreate):
    """Create a new item."""
    global next_id
    item = Item(id=next_id, name=item_create.name, description=item_create.description)
    items.append(item)
    next_id += 1
    return item

@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, item_update: ItemUpdate):
    """Update an existing item."""
    item = _find_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")

    updated = item.copy(update={
        k: v for k, v in item_update.dict(exclude_unset=True).items()
    })

    items[items.index(item)] = updated
    return updated

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    """Delete an item."""
    item = _find_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    items.remove(item)
