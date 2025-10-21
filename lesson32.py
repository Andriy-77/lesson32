from fastapi import FastAPI

app = FastAPI()

users = []

@app.post("/add_user")
def add_user(name: str):
    users.append(name)
    return {"message": f"Користувача '{name}' додано."}

@app.get("/get_users")
def get_users():
    return {"users": users}

@app.delete("/delete_user")
def delete_user(name: str):
    users.remove(name)
    return {"message": f"Користувача '{name}' видалено."}