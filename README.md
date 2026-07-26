# FastAPI Online School

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)](https://docs.pytest.org/)

Backend образовательной платформы на FastAPI, построенный по принципам Clean Architecture. Проект охватывает полный цикл работы онлайн-школы: от управления курсами и JWT-аутентификации до интерактивных заданий, аналитики прогресса и автоматической проверки кода в изолированных Docker-контейнерах.

Проект разработан в рамках курса **[«FastAPI для профессионалов: Онлайн-школа на чистой архитектуре»](https://stepik.org/course/281655/promo)** на Stepik.

## Возможности

- регистрация, вход по JWT и ролевая модель `student` / `author` / `admin`;
- создание курсов со структурой `Course → Module → Section → Lecture`;
- жизненный цикл курса: черновик, публикация и архивирование;
- публичный каталог, поиск, фильтры, теги, уровни сложности и отзывы;
- тесты с одиночным и множественным выбором, попытками и начислением баллов;
- обычные и кодовые задания, история отправок и ограничения на число попыток;
- асинхронная проверка решений через Redis-очередь и отдельный worker;
- безопасный Docker-runner для Python и Java с лимитами времени и памяти;
- прогресс студента, персональная и авторская аналитика;
- Redis-кеширование контента и оптимизация чтения индексами;
- unit-, integration- и end-to-end-тесты.

## Архитектура

Зависимости направлены к бизнес-ядру: доменные сущности не знают ни о FastAPI, ни о SQLAlchemy, ни о Redis.

```text
app/
├── domain/          # сущности, бизнес-правила и доменные исключения
├── application/     # use cases, DTO, интерфейсы репозиториев и сервисов
├── infrastructure/  # SQLAlchemy, Redis, JWT, очереди и Docker-runner
├── presentation/    # FastAPI-роуты, зависимости, схемы и обработчики ошибок
└── bootstrap/       # сборка инфраструктурных зависимостей и worker
```

Ключевые архитектурные решения:

- Repository и Unit of Work отделяют сценарии приложения от хранения данных;
- ORM-модели и мапперы изолированы от доменных сущностей;
- инфраструктурные реализации подключаются через интерфейсы application-слоя;
- HTTP API выступает только слоем доставки;
- длительная проверка кода вынесена из HTTP-запроса в очередь.

## Стек

- Python 3.12+
- FastAPI, Pydantic
- SQLAlchemy 2.0, Alembic, SQLite
- Redis
- PyJWT, pwdlib
- Docker
- Pytest, pytest-asyncio, HTTPX

## Быстрый старт

### 1. Клонируйте репозиторий

```bash
git clone https://github.com/Permin0ff/fastapi_online_school.git
cd fastapi_online_school
```

### 2. Создайте виртуальное окружение

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Для Windows:

```powershell
.venv\Scripts\activate
```

### 3. Установите зависимости

```bash
python -m pip install \
  fastapi uvicorn "sqlalchemy[asyncio]" aiosqlite alembic \
  pydantic-settings "pydantic[email]" pyjwt "pwdlib[argon2]" redis
```

Зависимости для запуска тестов:

```bash
python -m pip install pytest pytest-asyncio httpx
```

### 4. Настройте окружение

```bash
cp .env.example .env
```

Для локальной разработки достаточно значений из `.env.example`. Обязательно замените `JWT_SECRET_KEY`, если приложение будет доступно извне.

Основные настройки:

| Переменная | Назначение | Значение по умолчанию |
|---|---|---|
| `APP_DEBUG` | режим отладки | `true` |
| `API_PREFIX` | общий префикс API | `/api` |
| `DATABASE_URL` | URL базы данных | `sqlite+aiosqlite:///./fastapi_education.db` |
| `JWT_SECRET_KEY` | ключ подписи JWT | обязательное значение |
| `JWT_ACCESS_TOKEN_EXPIRE_MINUTES` | срок действия access token | `30` |
| `REDIS_URL` | подключение к Redis | `redis://localhost:6379/0` |
| `SUBMISSION_QUEUE_NAME` | имя очереди решений | `code-submissions` |
| `CONTENT_CACHE_TTL_SECONDS` | время жизни кеша | `300` |

### 5. Запустите Redis

Если Redis не установлен локально, его можно поднять в Docker:

```bash
docker run --name online-school-redis -p 6379:6379 -d redis:7-alpine
```

### 6. Примените миграции

```bash
alembic upgrade head
```

### 7. Запустите API

```bash
uvicorn app.main:app --reload
```

После запуска доступны:

- Swagger UI — [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc — [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
- OpenAPI JSON — [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json)

## Проверка кодовых решений

Для кодовых задач API, Redis, Docker daemon и worker должны работать одновременно. Запустите worker в отдельном терминале:

```bash
source .venv/bin/activate
python -m app.run_code_submission_worker
```

Worker забирает решения из Redis и запускает их без сети, в read-only-контейнере, с ограничениями CPU, памяти, количества процессов и времени выполнения.

Используемые образы:

- `python:3.12-alpine` — задания на Python;
- `eclipse-temurin:21-jdk-jammy` — задания на Java.

При первой проверке Docker скачает нужный образ автоматически.

## API

Все прикладные маршруты имеют префикс `/api`.

| Группа | Примеры | Назначение |
|---|---|---|
| Auth | `/api/auth/register`, `/api/auth/login`, `/api/auth/me` | регистрация, JWT и текущий пользователь |
| Content | `/api/courses`, `/api/courses/{id}/structure` | каталог и публичный учебный контент |
| Admin | `/api/admin/courses`, `/api/admin/sections/{id}/questions` | управление курсами и заданиями |
| Learning | `/api/learning/questions/{id}/attempts` | прохождение тестов и отправка решений |
| Profile | `/api/profile/me`, `/api/profile/me/courses/{id}/analytics` | профиль и аналитика студента |

Полный и актуальный список контрактов, параметров и схем ответов доступен в Swagger UI.

### Пример регистрации

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"student@example.com","password":"strongpassword123"}'
```

### Пример входа

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"student@example.com","password":"strongpassword123"}'
```

Передавайте полученный токен в защищённые маршруты:

```http
Authorization: Bearer <access_token>
```

## Тестирование

```bash
pytest tests -q
```

Для полного набора integration- и end-to-end-тестов должны быть доступны Redis и Docker daemon. Тесты используют отдельную временную SQLite-базу и не изменяют локальную базу приложения.

Запуск отдельных уровней:

```bash
pytest tests/unit -q
pytest tests/integration/api -q
pytest tests/integration/e2e -q
```

## Миграции

Создать миграцию после изменения ORM-моделей:

```bash
alembic revision --autogenerate -m "describe changes"
```

Применить миграции:

```bash
alembic upgrade head
```

Откатить последнюю:

```bash
alembic downgrade -1
```

## Учебный контекст

Репозиторий показывает развитие проекта от MVP до полноценной backend-платформы:

1. контентное ядро, Clean Architecture, persistence и JWT;
2. интерактивные тесты, попытки, баллы и прогресс;
3. обычные и кодовые задачи, очередь, worker и Docker-runner;
4. публикация курсов, каталог, поиск, отзывы, аналитика, индексы и кеширование.

Подробнее о программе, домашних заданиях и формате обучения — на странице курса **[«FastAPI для профессионалов»](https://stepik.org/course/281655/promo)**.
