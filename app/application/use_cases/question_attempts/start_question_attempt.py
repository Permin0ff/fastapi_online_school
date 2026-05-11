from dataclasses import dataclass
from uuid import UUID

from app.application.dto.question_attempt import (
    QuestionAttemptAnswerOptionDTO,
    StartQuestionAttemptDTO,
)
from app.application.exceptions import PermissionDeniedError, QuestionNotFoundError
from app.application.interfaces.unit_of_work import UnitOfWork
from app.domain.entities.user import User


@dataclass(slots=True)
class StartQuestionAttemptCommand:
    actor: User
    question_id: UUID


class StartQuestionAttemptUseCase:
    def __init__(self, uow: UnitOfWork) -> None:
        self.uow = uow

    async def execute(self, command: StartQuestionAttemptCommand) -> StartQuestionAttemptDTO:
        if not command.actor.can_take_learning_activities():
            raise PermissionDeniedError('User cannot start question attempts.')

        async with self.uow:
            question = await self.uow.questions.get_by_id(command.question_id)
            if question is None:
                raise QuestionNotFoundError('Question not found.')

            answer_options = await self.uow.answer_options.get_by_ids(question.answer_option_ids)
            question.validate_answer_options_configuration(answer_options)

            attempts = await self.uow.question_attempts.get_by_student_and_question(
                student_id=command.actor.id,
                question_id=question.id,
            )
            has_correct_attempt = any(attempt.is_correct() for attempt in attempts)

            question.ensure_attempt_available(
                existing_attempts_count=len(attempts),
                has_correct_attempt=has_correct_attempt,
            )

            return StartQuestionAttemptDTO(
                question_id=question.id,
                text=question.text,
                question_type=question.question_type,
                attempt_number=len(attempts) + 1,
                max_attempts=question.max_attempts,
                reward_points=question.reward_points,
                answer_options=[
                    QuestionAttemptAnswerOptionDTO(
                        id=option.id,
                        text=option.text,
                        position=option.position,
                    )
                    for option in sorted(answer_options, key=lambda item: item.position)
                ],
            )
