from app.presentation.api.schemas.auth import RegisterUserRequest, RegisteredUserResponse, \
    LoginRequest, TokenResponse, CurrentUserResponse
from app.presentation.api.schemas.content import (
    CourseListItemResponse,
    CourseResponse,
    CourseStructureResponse,
    LectureResponse,
    LectureStructureResponse,
    ModuleStructureResponse,
    SectionStructureResponse,
)
from app.presentation.api.schemas.courses import CreateCourseRequest, UpdateCourseRequest
from app.presentation.api.schemas.errors import ErrorResponse
from app.presentation.api.schemas.lectures import CreateLectureRequest, UpdateLectureRequest
from app.presentation.api.schemas.modules import (
    CreateModuleRequest,
    ModuleResponse,
    UpdateModuleRequest,
)
from app.presentation.api.schemas.sections import (
    CreateSectionRequest,
    SectionResponse,
    UpdateSectionRequest,
)

from app.presentation.api.schemas.questions import (
    AnswerOptionResponse,
    CreateAnswerOptionRequest,
    CreateQuestionRequest,
    QuestionResponse,
    UpdateAnswerOptionRequest,
    UpdateQuestionRequest,
)

from app.presentation.api.schemas.question_attempts import (
    QuestionAttemptResultResponse,
    StartQuestionAttemptResponse,
    SubmitQuestionAnswerRequest,
)

__all__ = [
    "CourseListItemResponse",
    "CourseResponse",
    "CourseStructureResponse",
    "LectureResponse",
    "LectureStructureResponse",
    "ModuleStructureResponse",
    "SectionStructureResponse",
    "CreateCourseRequest",
    "UpdateCourseRequest",
    "CreateModuleRequest",
    "UpdateModuleRequest",
    "ModuleResponse",
    "CreateSectionRequest",
    "UpdateSectionRequest",
    "SectionResponse",
    "CreateLectureRequest",
    "UpdateLectureRequest",
    "ErrorResponse",
    "RegisterUserRequest",
    "RegisteredUserResponse",
    "LoginRequest",
    "TokenResponse",
    "CurrentUserResponse",
    'CreateQuestionRequest',
    'UpdateQuestionRequest',
    'QuestionResponse',
    'CreateAnswerOptionRequest',
    'UpdateAnswerOptionRequest',
    'AnswerOptionResponse',
    'StartQuestionAttemptResponse',
    'SubmitQuestionAnswerRequest',
    'QuestionAttemptResultResponse',
]
