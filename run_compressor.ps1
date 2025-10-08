# PowerShell script to run Image Compressor
Write-Host "Starting Image Compressor..." -ForegroundColor Green
Write-Host ""

# Change to the correct directory
Set-Location "E:\sem 7\dl\image-compressor"

# Check if virtual environment exists
if (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Python environment found. Running application..." -ForegroundColor Yellow
    Write-Host ""
    
    # Run the application
    try {
        & ".venv\Scripts\python.exe" image_compressor.py
    }
    catch {
        Write-Host "Error running application: $_" -ForegroundColor Red
    }
}
else {
    Write-Host "Python environment not found. Please run setup first." -ForegroundColor Red
}

Write-Host ""
Write-Host "Press any key to exit..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
