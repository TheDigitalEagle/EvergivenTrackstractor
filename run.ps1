$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Python = Join-Path $ScriptDir '.venv\Scripts\python.exe'
if (-not (Test-Path $Python)) {
    Write-Error "Virtual environment not found. Run 'python -m venv .venv' and 'pip install -r requirements.txt' first."
    exit 1
}
& $Python (Join-Path $ScriptDir 'extract_tracking_numbers.py') @Args
