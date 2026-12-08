from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class File(BaseModel):
    path: str = Field(description='The path to the file to be created or modified')
    purpose:str = Field(description='The purpose of the file e.g. "main application logic", "data processing module", etc.')

class Plan(BaseModel):
    name: str = Field(description='The name of the app to be built')
    description: str = Field(description='A oneline of the app to be built, e.g. "A web application for manging personal finances"')
    techstack:str = Field(description='The tech stack to be used for the app. e.g, "python", "javascript", "react", "flask", etc')
    features:list[str] = Field(description='List of features that the app should have, e.g. "user authentication", "data visualization", etc"')
    fies:list[File]= Field(description='A list of files to be created, each with a "path" and "purpose"')

class ImplementationTask(BaseModel):
    model_config = ConfigDict(extra="forbid")

    filepath: str = Field(
        description="Path of the file to modify."
    )

    task_description: str = Field(
        description="Specific implementation instructions for this file."
    )


class TaskPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    implementation_steps: list[ImplementationTask] = Field(
        description="Ordered list of implementation tasks."
    )

class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The plan for the task to be implemented")
    current_step_idx: int = Field(0, description="The index of the current step in the implementation steps")
    current_file_content: Optional[str] = Field(None, description="The content of the file currently being edited or created")

