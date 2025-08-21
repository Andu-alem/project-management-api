from motor.motor_asyncio import AsyncIOMotorCollection
from pymongo import ReturnDocument
from fastapi import HTTPException
from models import Project, UserModel, Token, NewTask, NewProject, SingleProjectResponse, ProjectsListResponse, CreateProjectResponse
from bson import ObjectId
from typing import List, Optional
from uuid import uuid4

class ProjectRepository:
    def __init__(self, project_collection: AsyncIOMotorCollection):
        self._project_collection = project_collection

    async def create_project(self, project: NewProject, user: UserModel, session=None):
        response = await self._project_collection.insert_one(
            {
                "user": ObjectId(user.id),
                "title": project.title,
                "description": project.description,
                "tasks": [{
                    "id": uuid4().hex,
                    "title": task.title,
                    "description": task.description,
                    "is_completed": False
                } for task in project.tasks]
            },
            session=session
        )
        
        if response is None:
            raise HTTPException(
                status_code=500,
                detail="Failed to create project"
            )

        return CreateProjectResponse(
            project_id = str(response.inserted_id)
        )

    async def get_projects(self, user: UserModel, session=None):

        projects = []
        async for doc in self._project_collection.find({ "user": ObjectId(user.id) }, session=session):
            projects.append(
                Project.from_doc(doc)
            )

        if not projects:
            raise HTTPException(
                status_code=404,
                detail="No projects found for this user"
            )

        return ProjectsListResponse(
            projects = projects
        )

    async def get_project_by_id(self, id, user: UserModel, session=None):
        project = await self._project_collection.find_one({
            "_id": ObjectId(id),
            "user": ObjectId(user.id)
        }, session=session)

        if not project:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return SingleProjectResponse(
            project = Project.from_doc(project)
        )

    async def add_task(self, project_id, task: NewTask, user: UserModel, session=None):
        project = await self._project_collection.find_one_and_update(
            { "user": ObjectId(user.id), "_id": ObjectId(project_id) },
            {
                "$push": {
                    "tasks": {
                        "id": uuid4().hex,
                        "title": task.title,
                        "description": task.description,
                        "is_completed": task.is_completed
                    }
                }
            },
            session=None,
            return_document=ReturnDocument.AFTER
        )

        if not project:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return SingleProjectResponse(
            project = Project.from_doc(project)
        )

    async def update_project_task_status(self, project_id, task_id, is_completed, user: UserModel, session=None):
        project = await self._project_collection.find_one_and_update(
            { "user": ObjectId(user.id), "_id": ObjectId(project_id), "tasks.id": task_id },
            {
                "$set": {
                    "tasks.$.is_completed": is_completed
                }
            },
            session=session,
            return_document=ReturnDocument.AFTER
        )

        if not project:
            raise HTTPException(
                status_code=404,
                detail="Project or task not found"
            )

        return SingleProjectResponse(
            project = Project.from_doc(project)
        )

    async def delete_project(self, project_id: str, user: UserModel, session=None):
        response = await self._project_collection.delete_one(
            { "_id": ObjectId(project_id), "user": ObjectId(user.id) },
            session=session
        )

        if response.deleted_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return response.deleted_count == 1


