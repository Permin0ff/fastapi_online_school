import asyncio

from app.infrastructure.workers.code_submission_worker import CodeSubmissionWorker


async def main() -> None:
    worker = build_code_submission_worker()
    await worker.run_forever()


if __name__ == '__main__':
    asyncio.run(main())