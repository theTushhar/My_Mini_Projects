from fastapi import FastAPI
import Todo_Router as router

app = FastAPI(title="CRUD APP")

app.include_router(router.router)

@app.get("/", tags=["Main"])
def indexView():
    return{
        "message":"Hello World !!"
        }
    