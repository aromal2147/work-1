
from fastapi import APIRouter, HTTPException, Query, Response, status

from app.data import tasks
from app.schemas import Task, TaskCreate, TaskUpdate


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.get("/", response_model=list[Task])
def get_tasks(
    search: str | None = None,
    task_status: str | None = Query(default=None, alias="status"),
    limit: int = Query(default=10, ge=1, le=100),
):
    results = tasks

    if search:
        results = [
            task for task in results
            if search.lower() in task["title"].lower()
        ]

    if task_status:
        results = [
            task for task in results
            if task["status"] == task_status
        ]

    return results[:limit]


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )


@router.post(
    "/",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
)
def create_task(task: TaskCreate):
    new_task = task.model_dump()

    new_task["id"] = max(
        (item["id"] for item in tasks),
        default=0,
    ) + 1

    tasks.append(new_task)

    return new_task


@router.put("/{task_id}", response_model=Task)
def replace_task(task_id: int, updated_task: TaskCreate):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            replacement = updated_task.model_dump()
            replacement["id"] = task_id
            tasks[index] = replacement
            return replacement

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, updates: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            changes = updates.model_dump(exclude_unset=True)
            task.update(changes)
            return task

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(index)
            return Response(status_code=status.HTTP_204_NO_CONTENT)

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Task not found",
    )
