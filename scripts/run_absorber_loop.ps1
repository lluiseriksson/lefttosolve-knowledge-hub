<#
.SYNOPSIS
  Zero-credit autonomous Left-to-Solve absorber loop for MSI.
  Survives Antigravity Gmail account rotations cleanly.
#>
param(
    [int]$IntervalMinutes = 10,
    [int]$EnrichBudget = 35,
    [int]$EnrichFrontiers = 4,
    [int]$BackfillBudget = 15
)

$ErrorActionPreference = "Continue"
$Root   = "C:\Users\lluis\.gemini\antigravity\scratch\lefttosolve-knowledge-hub"
$Py     = "C:\Users\lluis\tools\venv\Scripts\python.exe"
$Script = Join-Path $Root "scripts\absorb_lefttosolve.py"
$LogDir = Join-Path $Root "state"
$Log    = Join-Path $LogDir "autonomous_loop.log"
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null

$env:PATH = "C:\Users\lluis\tools\mingit\cmd;C:\Users\lluis\tools\gh\bin;" + $env:PATH

while ($true) {
    $ts = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    try {
        $out = & $Py $Script --enrich-budget $EnrichBudget --enrich-frontiers $EnrichFrontiers --backfill-budget $BackfillBudget 2>&1 | Out-String
        $compact = ($out -replace "`r?`n", " ").Trim()
        if ($compact.Length -gt 600) { $compact = $compact.Substring(0, 600) + "..." }
        Add-Content -Path $Log -Value "[$ts] $compact" -Encoding UTF8
    } catch {
        Add-Content -Path $Log -Value "[$ts] ERROR: $_" -Encoding UTF8
    }
    # Keep log bounded to last 300 lines
    try {
        $lines = Get-Content -Path $Log -Tail 300 -ErrorAction SilentlyContinue
        if ($lines) { Set-Content -Path $Log -Value $lines -Encoding UTF8 }
    } catch {}
    Start-Sleep -Seconds ($IntervalMinutes * 60)
}
