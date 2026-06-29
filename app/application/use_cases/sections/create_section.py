from dataclasses import dataclass
from uuid import UUID, uuid4

from app.application.interfaces.content_cache import ContentCache
from app.application.interfaces.unit_of_work import UnitOfWork
from app.application.services.course_access_service import CourseAccessService
from app.domain.entities.section import Section
from app.domain.entities.user import User


@dataclass(slots=True)
class CreateSectionCommand:
    actor: User
    module_id: UUID
    title: str
    description: str
    position: int


class CreateSectionUseCase:
    def __init__(self, uow: UnitOfWork, content_cache: ContentCache | None = None) -> None:
        self.uow = uow
        self.content_cache = content_cache
        self.course_access_service = CourseAccessService(uow)

    async def execute(self, command: CreateSectionCommand) -> Section:
        async with self.uow:
            module = await self.course_access_service.ensure_can_manage_module(
                actor=command.actor,
                module_id=command.module_id,
            )

            section = Section(
                id=uuid4(),
                module_id=command.module_id,
                title=command.title,
                description=command.description,
                position=command.position,
            )
            module.add_section(section.id)
            await self.uow.sections.add(section)
            await self.uow.modules.update(module)
            await self.uow.commit()

            if self.content_cache is not None:
                await self.content_cache.invalidate_course(
                    module.course_id
                )

            return section
