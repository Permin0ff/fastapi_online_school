from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.application.exceptions import (
    ApplicationError,
    AnswerOptionNotFoundError,
    CourseNotFoundError,
    LectureNotFoundError,
    ModuleNotFoundError,
    PermissionDeniedError as ApplicationPermissionDeniedError,
    QuestionAttemptNotFoundError,
    QuestionNotFoundError,
    SectionNotFoundError,
)
from app.domain.exceptions import DomainError
from app.presentation.api.schemas import ErrorResponse
from app.presentation.exceptions import (
    AuthenticationError,
    PermissionDeniedError as PresentationPermissionDeniedError,
)
from app.application.exceptions import CoursePublicationNotReadyError
from app.presentation.api.schemas.course_publication import (
    CoursePublicationErrorResponse,
    CoursePublicationIssueResponse,
)

def build_error_response(error: str, message: str, status_code: int) -> JSONResponse:
    payload = ErrorResponse(error=error, message=message)
    return JSONResponse(status_code=status_code, content=payload.model_dump())


async def domain_error_handler(request: Request, exc: DomainError) -> JSONResponse:
    return build_error_response(
        error="domain_error",
        message=str(exc),
        status_code=status.HTTP_400_BAD_REQUEST,
    )


async def application_error_handler(request: Request, exc: ApplicationError) -> JSONResponse:
    return build_error_response(
        error="application_error",
        message=str(exc),
        status_code=status.HTTP_400_BAD_REQUEST,
    )


async def course_not_found_handler(request: Request, exc: CourseNotFoundError) -> JSONResponse:
    return build_error_response(
        error="course_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def module_not_found_handler(request: Request, exc: ModuleNotFoundError) -> JSONResponse:
    return build_error_response(
        error="module_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def section_not_found_handler(request: Request, exc: SectionNotFoundError) -> JSONResponse:
    return build_error_response(
        error="section_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def lecture_not_found_handler(request: Request, exc: LectureNotFoundError) -> JSONResponse:
    return build_error_response(
        error="lecture_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def authentication_error_handler(request: Request, exc: AuthenticationError) -> JSONResponse:
    return build_error_response(
        error="authentication_error",
        message=str(exc),
        status_code=status.HTTP_401_UNAUTHORIZED,
    )


async def application_permission_denied_handler(
    request: Request,
    exc: ApplicationPermissionDeniedError,
) -> JSONResponse:
    return build_error_response(
        error="permission_denied",
        message=str(exc),
        status_code=status.HTTP_403_FORBIDDEN,
    )


async def presentation_permission_denied_handler(
    request: Request,
    exc: PresentationPermissionDeniedError,
) -> JSONResponse:
    return build_error_response(
        error="permission_denied",
        message=str(exc),
        status_code=status.HTTP_403_FORBIDDEN,
    )


async def question_not_found_handler(request: Request, exc: QuestionNotFoundError) -> JSONResponse:
    return build_error_response(
        error="question_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def answer_option_not_found_handler(
    request: Request,
    exc: AnswerOptionNotFoundError,
) -> JSONResponse:
    return build_error_response(
        error="answer_option_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def question_attempt_not_found_handler(
    request: Request,
    exc: QuestionAttemptNotFoundError,
) -> JSONResponse:
    return build_error_response(
        error="question_attempt_not_found",
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


from app.application.exceptions import (
    CodeSubmissionNotFoundError,
    CodeTaskNotFoundError,
    TaskNotFoundError,
    TestCaseNotFoundError,
)


async def task_not_found_handler(request: Request, exc: TaskNotFoundError) -> JSONResponse:
    return build_error_response(
        error='task_not_found',
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def code_task_not_found_handler(
    request: Request,
    exc: CodeTaskNotFoundError,
) -> JSONResponse:
    return build_error_response(
        error='code_task_not_found',
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def test_case_not_found_handler(
    request: Request,
    exc: TestCaseNotFoundError,
) -> JSONResponse:
    return build_error_response(
        error='test_case_not_found',
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )


async def code_submission_not_found_handler(
    request: Request,
    exc: CodeSubmissionNotFoundError,
) -> JSONResponse:
    return build_error_response(
        error='code_submission_not_found',
        message=str(exc),
        status_code=status.HTTP_404_NOT_FOUND,
    )

async def course_publication_not_ready_handler(
    request: Request,
    exc: CoursePublicationNotReadyError,
) -> JSONResponse:
    payload = CoursePublicationErrorResponse(
        error='course_publication_not_ready',
        message=str(exc),
        issues=[
            CoursePublicationIssueResponse(
                code=str(issue.code),
                message=issue.message,
                entity_id=issue.entity_id,
            )
            for issue in exc.readiness.issues
        ],
    )
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content=payload.model_dump(mode='json'),
    )

def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(DomainError, domain_error_handler)
    app.add_exception_handler(ApplicationError, application_error_handler)
    app.add_exception_handler(AuthenticationError, authentication_error_handler)
    app.add_exception_handler(
        ApplicationPermissionDeniedError,
        application_permission_denied_handler,
    )
    app.add_exception_handler(
        PresentationPermissionDeniedError,
        presentation_permission_denied_handler,
    )
    app.add_exception_handler(CourseNotFoundError, course_not_found_handler)
    app.add_exception_handler(ModuleNotFoundError, module_not_found_handler)
    app.add_exception_handler(SectionNotFoundError, section_not_found_handler)
    app.add_exception_handler(LectureNotFoundError, lecture_not_found_handler)
    app.add_exception_handler(QuestionNotFoundError, question_not_found_handler)
    app.add_exception_handler(AnswerOptionNotFoundError, answer_option_not_found_handler)
    app.add_exception_handler(QuestionAttemptNotFoundError, question_attempt_not_found_handler)
    app.add_exception_handler(TaskNotFoundError, task_not_found_handler)
    app.add_exception_handler(CodeTaskNotFoundError, code_task_not_found_handler)
    app.add_exception_handler(TestCaseNotFoundError, test_case_not_found_handler)
    app.add_exception_handler(CodeSubmissionNotFoundError, code_submission_not_found_handler)
    app.add_exception_handler(CoursePublicationNotReadyError, course_publication_not_ready_handler)
