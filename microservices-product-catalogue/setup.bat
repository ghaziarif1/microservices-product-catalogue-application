@echo off
REM Microservices Product Catalogue Setup Script for Windows

setlocal enabledelayedexpansion

echo ========================================
echo Microservices Product Catalogue Setup
echo ========================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if errorlevel 1 (
    echo Docker is not installed. Please install Docker Desktop first.
    pause
    exit /b 1
)

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo Docker Compose is not installed. Please install Docker Desktop with Compose.
    pause
    exit /b 1
)

echo Checking Docker versions...
docker --version
docker-compose --version
echo.

REM Create .env file if it doesn't exist
if not exist .env (
    echo Creating .env file from .env.example...
    copy .env.example .env
    echo .env file created
    echo.
) else (
    echo .env file already exists
    echo.
)

REM Stop existing containers
echo Stopping any existing containers...
docker-compose down 2>nul
echo.

REM Build images
echo Building Docker images ^(this may take a few minutes^)...
docker-compose build --pull
if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)
echo Build completed successfully
echo.

REM Start services
echo Starting services...
docker-compose up -d
if errorlevel 1 (
    echo Failed to start services!
    pause
    exit /b 1
)
echo Services started
echo.

REM Wait for services
echo Waiting for services to become healthy...
timeout /t 10 /nobreak
echo.

REM Show status
echo Checking service status...
docker-compose ps
echo.

REM Show endpoints
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Access your applications:
echo   API Gateway: http://localhost
echo   Public Website: http://localhost:3000
echo   Admin Panel: http://localhost:4200
echo.
echo API Documentation:
echo   Product Service: http://localhost:8001/api/v1/docs
echo   Analytics Service: http://localhost:8003/api/v1/docs
echo.

REM Ask about seeding
set /p SEED="Do you want to seed initial data from DummyJSON? (y/n): "
if /i "%SEED%"=="y" (
    echo Seeding products from DummyJSON...
    powershell -Command "Invoke-WebRequest -Uri 'http://localhost:8001/api/v1/products/seed' -Method POST"
    echo.
    echo Products seeded successfully
    echo.
)

REM Show next steps
echo Next steps:
echo   1. Open http://localhost:3000 in your browser
echo   2. Browse products and explore the application
echo   3. Visit http://localhost:4200 for the admin panel
echo.
echo Useful commands:
echo   View logs: docker-compose logs -f
echo   Stop services: docker-compose down
echo   Restart services: docker-compose restart
echo.
echo For more information, see README.md and DEPLOYMENT.md
echo.
pause
