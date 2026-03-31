from fastapi import FastAPI, HTTPException

app = FastAPI()

# fake database
users = []
items = []

# REGISTER
@app.post("/register")
def register(user: dict):
    users.append(user)
    return {"msg": "User registered"}

# LOGIN
@app.post("/login")
def login(user: dict):
    if user in users:
        return {"token": "fake-token-user"}
    raise HTTPException(status_code=401, detail="Unauthorized")

# GET ITEMS
@app.get("/items")
def get_items():
    return items

# CREATE ITEM
@app.post("/items")
def create_item(item: dict):
    items.append(item)
    return {"msg": "Item added"}

# DELETE ITEM (anggap ini admin)
@app.delete("/items/{id}")
def delete_item(id: int):
    if id >= len(items):
        raise HTTPException(status_code=404)
    items.pop(id)
    return {"msg": "Deleted"}