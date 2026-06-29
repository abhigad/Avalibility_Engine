Write-Host "Starting all FastAPI services in separate windows..." -ForegroundColor Cyan

Start-Process powershell -ArgumentList "-NoExit", "uvicorn metadata_service.main:app --port 8001 --reload"
Start-Process powershell -ArgumentList "-NoExit", "uvicorn rights_service.main:app --port 8002 --reload"
Start-Process powershell -ArgumentList "-NoExit", "uvicorn deals_service.main:app --port 8003 --reload"
Start-Process powershell -ArgumentList "-NoExit", "uvicorn rules_service.main:app --port 8004 --reload"
Start-Process powershell -ArgumentList "-NoExit", "uvicorn decision_service.main:app --port 8005 --reload"

Write-Host "All services started in separate PowerShell windows." -ForegroundColor Green
