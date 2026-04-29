from arq import Worker
from core.config import settings


class WorkerSettings:
    functions = []  # Will be populated in phase 2
    redis_host = settings.REDIS_HOST
    redis_port = settings.REDIS_PORT
    redis_db = settings.REDIS_DB
    max_jobs = settings.MAX_CONCURRENT_TASKS
    job_timeout = settings.TASK_TIMEOUT_SECONDS
