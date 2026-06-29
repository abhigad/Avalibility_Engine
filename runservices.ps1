$ports = 8001,8002,8003,8004,8005



    try {
        # Start Metadata Service
    Start-Job -ScriptBlock { uvicorn metadata_service.main:app --port 8001 --reload }

# Start Rights Service
    Start-Job -ScriptBlock { uvicorn rights_service.main:app --port 8002 --reload }

# Start Deals Service
    Start-Job -ScriptBlock { uvicorn deals_service.main:app --port 8003 --reload }

# Start Rules Service
    Start-Job -ScriptBlock { uvicorn rules_service.main:app --port 8004 --reload }

# Start Decision Service
    Start-Job -ScriptBlock { uvicorn decision_service.main:app --port 8005 --reload }

Get-Process | Select-String uvicorn

    }
    catch {
        Write-Host "  -> FAILED"
        Write-Host "Error: $($_.Exception.Message)"
    }













#Invoke-WebRequest http://localhost:8001/health
#Invoke-WebRequest http://localhost:8002/health
#Invoke-WebRequest http://localhost:8003/health
#Invoke-WebRequest http://localhost:8004/health
#Invoke-WebRequest http://localhost:8005/health
