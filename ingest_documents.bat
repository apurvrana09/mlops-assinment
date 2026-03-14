@echo off
REM Document Ingestion Script (Windows)
REM Run this after the application is up and running
REM Usage: ingest_documents.bat

echo ==================================================
echo Enterprise Knowledge Assistant - Data Ingestion
echo ==================================================
echo.

REM Configuration
set API_URL=http://localhost:8000/api/v1
set WAIT_TIME=5

REM Check if application is running
echo Checking if application is running...
curl -s "%API_URL%/health" >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Application is not running!
    echo Please start the application first with: docker compose up -d
    exit /b 1
)
echo [OK] Application is running
echo.

REM Document list
set DOC1=./data/docs/leave_policy.txt
set DOC2=./data/docs/onboarding_sop.txt
set DOC3=./data/docs/it_guidelines.txt

echo Starting document ingestion (one at a time)...
echo.

REM Ingest document 1
echo Ingesting: leave_policy.txt
curl -s -X POST "%API_URL%/ingest" ^
    -H "Content-Type: application/json" ^
    -d "{\"file_path\": \"%DOC1%\", \"force_reindex\": false}"
echo.
timeout /t %WAIT_TIME% /nobreak >nul

REM Ingest document 2
echo Ingesting: onboarding_sop.txt
curl -s -X POST "%API_URL%/ingest" ^
    -H "Content-Type: application/json" ^
    -d "{\"file_path\": \"%DOC2%\", \"force_reindex\": false}"
echo.
timeout /t %WAIT_TIME% /nobreak >nul

REM Ingest document 3
echo Ingesting: it_guidelines.txt
curl -s -X POST "%API_URL%/ingest" ^
    -H "Content-Type: application/json" ^
    -d "{\"file_path\": \"%DOC3%\", \"force_reindex\": false}"
echo.

echo ==================================================
echo Ingestion Complete!
echo ==================================================
echo.
echo Test the RAG system with:
echo curl -X POST %API_URL%/ask ^
echo   -H "Content-Type: application/json" ^
echo   -d "{\"query\": \"What is our leave policy?\"}"
echo.
pause
