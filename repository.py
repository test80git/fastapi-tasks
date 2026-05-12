# repository.py

from database import Model, new_session, TaskOrm
from schemas import STask_Add, STask
from sqlalchemy import select


class TaskRepository():

    @classmethod
    async def find_all(cls) -> list[STask]:
        async with new_session() as session:
            query = select(TaskOrm)
            result = await session.execute(query)
            task_models = result.scalars().all()
            task_schemas = [STask.model_validate(model, from_attributes=True) for model in task_models]
            return task_schemas


    @classmethod
    async def find_by_id(cls, task_id: int) -> STask | None:
        async with new_session() as session:
            query = select(TaskOrm).where(TaskOrm.id == task_id)
            result = await session.execute(query)
            task_model = result.scalar_one_or_none()
            if task_model:
                return STask.model_validate(task_model, from_attributes=True)
            return None


    @classmethod
    async def add_one(cls, data: STask_Add) -> int:
        async with new_session() as session:
            task_dict = data.model_dump()
            task = TaskOrm(**task_dict)
            session.add(task)
            await session.flush()
            await session.commit()
            return task.id


