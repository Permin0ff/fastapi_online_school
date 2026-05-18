from dataclasses import dataclass
from uuid import UUID

from app.domain.entities.execution_result import ExecutionStatus


@dataclass(slots=True)
class CompleteCodeSubmissionCommand:
    submission_id: UUID
    status: ExecutionStatus
    passed_test_cases: int = 0
    total_test_cases: int = 0
    stdout: str = ''
    stderr: str = ''
    error_message: str = ''
    exit_code: int | None = None


from uuid import uuid4

from app.application.exceptions import (
    CodeSubmissionNotFoundError,
    CodeTaskNotFoundError,
    ModuleNotFoundError,
    SectionNotFoundError,
)
from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.execution_result import ExecutionResult
from app.domain.entities.progress import Progress


class CompleteCodeSubmissionUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, command: CompleteCodeSubmissionCommand):
        async with self.uow:
            submission = await self.uow.code_submissions.get_by_id(command.submission_id)
            if submission is None:
                raise CodeSubmissionNotFoundError('CodeSubmission not found.')

            result = ExecutionResult(
                submission_id=submission.id,
                status=command.status,
                passed_test_cases=command.passed_test_cases,
                total_test_cases=command.total_test_cases,
                stdout=command.stdout,
                stderr=command.stderr,
                error_message=command.error_message,
                exit_code=command.exit_code,
            )

            if submission.status.value == 'pending':
                submission.mark_running()

            submission.apply_execution_result(result)
            await self.uow.code_submissions.update(submission)

            if result.is_successful():
                code_task = await self.uow.code_tasks.get_by_id(submission.code_task_id)
                if code_task is None:
                    raise CodeTaskNotFoundError('CodeTask not found.')

                section = await self.uow.sections.get_by_id(code_task.section_id)
                if section is None:
                    raise SectionNotFoundError('Section not found.')

                module = await self.uow.modules.get_by_id(section.module_id)
                if module is None:
                    raise ModuleNotFoundError('Module not found.')

                progress = await self.uow.progress.get_by_student_and_course(
                    student_id=submission.student_id,
                    course_id=module.course_id,
                )

                progress_is_new = progress is None
                if progress is None:
                    progress = Progress(
                        id=uuid4(),
                        student_id=submission.student_id,
                        course_id=module.course_id,
                    )

                progress_changed = progress.complete_code_task(
                    code_task_id=code_task.id,
                    reward_points=code_task.reward_points,
                )
                if progress_changed:
                    progress.sync_section_completion(
                        section,
                        completed_code_task_ids=progress.completed_code_task_ids,
                    )
                    progress.sync_module_completion(module)

                    if progress_is_new:
                        await self.uow.progress.add(progress)
                    else:
                        await self.uow.progress.update(progress)

            await self.uow.commit()
            return submission