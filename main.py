from fastapi import FastAPI 
from API.routes.auth import router as auth_router

app = FastAPI()

app.include_router(auth_router)

@app.get("/__routes")
def list_routes():
    return [
        {
            "path": route.path,
            "methods": list(route.methods)
        }
        for route in app.routes
    ]
