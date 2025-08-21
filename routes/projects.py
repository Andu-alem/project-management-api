from fastapi import FastAPI, APIRouter, Request, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from models import (
    NewProject, NewTask, SingleProjectResponse,
    ProjectsListResponse, CreateProjectResponse, TaskStatusUpdate, UserModel
)
from databases.projects import ProjectRepository
from utils import decode_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_router(app: FastAPI) -> APIRouter:

    # Get the current user from the token
    async def get_current_user(request: Request ,token: str = Depends(oauth2_scheme)) -> None:
        payload = decode_token(token)
        email = payload.get("email")

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Invalid authentication credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )
        
        user = await app.users.find_user(email)
        if user is None:
            raise HTTPException(
                status_code=401,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )
        request.state.current_user = user
    
    router = APIRouter(
        prefix="/projects", 
        tags=["projects"],
        dependencies=[Depends(get_current_user)]
    )

    @router.get("", response_model=ProjectsListResponse)
    async def get_all_projects(request: Request):

        return await app.projects.get_projects(user=request.state.current_user)


    @router.post("", status_code=201, response_model=CreateProjectResponse)
    async def project(
        project: NewProject, 
        request: Request):

        return await app.projects.create_project(project, user=request.state.current_user)


    @router.get("/{project_id}", response_model=SingleProjectResponse)
    async def get_project(
        project_id: str, 
        current_user: UserModel = Depends(get_current_user)):

        return await app.projects.get_project_by_id(project_id, user=request.state.current_user)


    @router.delete("/{project_id}")
    async def delete_project(
        project_id: str, 
        current_user: UserModel = Depends(get_current_user)) -> bool:

        return await app.projects.delete_project(project_id, user=request.state.current_user)


    @router.post("/{project_id}/tasks", status_code=201, response_model=SingleProjectResponse)
    async def add_task_to_project(
        project_id:str, 
        task: NewTask, 
        current_user: UserModel = Depends(get_current_user)):

        return await app.projects.add_task(project_id, task, user=request.state.current_user)


    @router.put("/{project_id}/tasks/{task_id}", response_model=SingleProjectResponse)
    async def update_task_status(
        project_id: str, 
        task_id: str, 
        status: TaskStatusUpdate, 
        current_user: UserModel = Depends(get_current_user)):

        return await app.projects.update_project_task_status(project_id, task_id, status.is_completed, user=request.state.current_user)

    return router

