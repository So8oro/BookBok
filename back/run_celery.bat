@echo off
echo Starting Celery Worker for BookBok...
echo Make sure Redis is running before starting this worker
echo.

REM Celery Worker 시작
celery -A bookbok worker --loglevel=info --pool=solo 