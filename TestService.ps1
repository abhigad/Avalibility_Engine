$ports = 8001,8002,8003,8004,8005

Get-Process | Select-String uvicorn

try {
    foreach ($p in $ports) {
        Write-Host "Checking port $p..."
        $res = Invoke-RestMethod "http://localhost:$p/health"
        Write-Host "  -> $($res.status)"
    }
}
catch {
    Write-Host "  -> FAILED"
    Write-Host "Error: $($_.Exception.Message)"
}