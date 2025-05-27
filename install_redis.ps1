# Redis 설치 및 실행 스크립트 (Windows)

Write-Host "=== BookBok Redis 설치 및 실행 스크립트 ===" -ForegroundColor Green
Write-Host ""

# 1. Chocolatey를 통한 Redis 설치
Write-Host "1. Chocolatey를 통한 Redis 설치" -ForegroundColor Yellow
Write-Host "다음 명령을 관리자 권한 PowerShell에서 실행하세요:" -ForegroundColor Cyan
Write-Host "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
Write-Host "choco install redis-64"
Write-Host ""

# 2. Docker를 통한 Redis 실행
Write-Host "2. Docker를 통한 Redis 실행 (권장)" -ForegroundColor Yellow
Write-Host "다음 명령을 실행하여 Redis를 Docker 컨테이너로 실행:" -ForegroundColor Cyan
Write-Host "docker run -d --name redis-server -p 6379:6379 redis:latest"
Write-Host ""

# 3. WSL을 통한 Redis 설치
Write-Host "3. WSL (Windows Subsystem for Linux)을 통한 설치" -ForegroundColor Yellow
Write-Host "WSL Ubuntu에서 다음 명령 실행:" -ForegroundColor Cyan
Write-Host "sudo apt update"
Write-Host "sudo apt install redis-server"
Write-Host "sudo service redis-server start"
Write-Host ""

# 4. 수동 설치
Write-Host "4. 수동 설치" -ForegroundColor Yellow
Write-Host "1. https://github.com/microsoftarchive/redis/releases 에서 최신 버전 다운로드"
Write-Host "2. 압축 해제 후 redis-server.exe 실행"
Write-Host ""

# Redis 연결 테스트
Write-Host "=== Redis 연결 테스트 ===" -ForegroundColor Green
Write-Host "Redis가 실행된 후 다음 명령으로 연결을 확인하세요:" -ForegroundColor Cyan
Write-Host "redis-cli ping"
Write-Host "응답: PONG (정상)"
Write-Host ""

# 추가 정보
Write-Host "=== 추가 정보 ===" -ForegroundColor Green
Write-Host "- Redis 기본 포트: 6379"
Write-Host "- Redis 설정 파일: redis.conf"
Write-Host "- Redis 로그 확인: redis-cli monitor"
Write-Host "- BookBok Celery 실행: run_celery.bat"

Read-Host "Press Enter to continue..." 