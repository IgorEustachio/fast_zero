from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from fast_zero.database import get_session
from fast_zero.models import Todo, User
from fast_zero.schemas import FilterTodo, TodoList, TodoPublic, TodoSchema
from fast_zero.security import get_current_user

T_CurrentUser = Annotated[User, Depends(get_current_user)]
T_Session = Annotated[AsyncSession, Depends(get_session)]

router = APIRouter(prefix='/todos', tags=['todos'])


@router.post('/', response_model=TodoPublic)
async def create_todo(
    todo: TodoSchema, session: T_Session, user: T_CurrentUser
):
    db_todo = Todo(
        title=todo.title,
        description=todo.description,
        status=todo.status,
        user_id=user.id,
    )
    session.add(db_todo)
    await session.commit()
    await session.refresh(db_todo)
    return db_todo


@router.get('/', response_model=TodoList)
async def list_todos(
    user: T_CurrentUser,
    session: T_Session,
    todo_filter: Annotated[FilterTodo, Query()],
):
    query = select(Todo).where(Todo.user_id == user.id)

    if todo_filter.title:
        query = query.filter(Todo.title.contains(todo_filter.title))

    if todo_filter.description:
        query = query.filter(
            Todo.description.contains(todo_filter.description)
        )

    if todo_filter.state:
        # usamos == e nao contain pq state é uma lista enumerada
        query = query.filter(Todo.state == todo_filter.state)

    todos = await session.scalar(
        query.limit(todo_filter.limit).offset(todo_filter.offset)
    )

    return todos
