@echo off
echo Starting Celery Worker for BookBok...
echo.

REM 가상환경 활성화
echo Activating virtual environment...
call venv\Scripts\activate

REM Redis 서버 실행 확인
echo Checking Redis connection...
redis-cli ping >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Redis server is not running!
    echo Please start Redis first:
    echo   - Install Redis from https://github.com/microsoftarchive/redis/releases
    echo   - Or use Docker: docker run -d -p 6379:6379 redis:latest
    echo   - Or use WSL: sudo service redis-server start
    echo.
    pause
    exit /b 1
)

echo Redis is running successfully!
echo.

REM Celery Worker 시작 (Windows용 옵션)
echo Starting Celery Worker...
celery -A bookbok worker --loglevel=info --pool=solo

REM 오류 발생 시 메시지 출력
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to start Celery worker
    echo Please check:
    echo 1. Virtual environment is activated
    echo 2. All packages are installed: pip install -r requirements.txt
    echo 3. Redis server is running
    echo 4. Django settings are correct
    pause
) 