from fastapi import FastAPI
from databases.base import lifespan
from routes import projects, auth

app = FastAPI(lifespan=lifespan, docs_url="/docs")


app.include_router(auth.get_router(app))
app.include_router(projects.get_router(app))


@app.get("/")
def read_root():
    return "Hello, this is the project mangament backend entry point"

