from fastapi import FastAPI
from databases.base import lifespan
from routes import projects, auth
from starlette.middleware.cors import CORSMiddleware

app = FastAPI(lifespan=lifespan, docs_url="/docs")

app.add_middleware(
    middleware_class = CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

app.include_router(auth.get_router(app))
app.include_router(projects.get_router(app))

@app.get("/")
def read_root():
    return "Hello, this is the project mangament backend entry point"

