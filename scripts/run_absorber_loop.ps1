<#
.SYNOPSIS
  Zero-credit autonomous Multi-Platform Knowledge Absorber loop for MSI.
  Runs Left-to-Solve every IntervalMinutes (10 min) and Multi-Platform sync
  (Prove2Me/Formalpedia, Palomar, ErdosProblems, DeepMind PaperLib) every 30 min.
  Survives Antigravity Gmail account rotations cleanly.
#>
param(
    [int]$IntervalMinutes = 10,
    [int]$EnrichBudget = 35,
    [int]$EnrichFrontiers = 4,
    [int]$BackfillBudget = 15,
    [int]$PlatformEveryCycles = 3
)

$ErrorActionPreference = "Continue"
$Root   = "C:\Users\lluis\.gemini\antigravity\scratch\lefttosolve-knowledge-hub"
$Py     = "C:\Users\lluis\tools\venv\Scripts\python.exe"
$Script = Join-Path $Root "scripts\absorb_lefttosolve.py"
$Plat   = Join-Path $Root "scripts\absorb_platforms.py"
$LogDir = Join-Path $Root "state"
$Log    = Join-Path $LogDir "autonomous_loop.log"
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null

$env:PATH = "C:\Users\lluis\tools\mingit\cmd;C:\Users\lluis\tools\gh\bin;" + $env:PATH
$iter = 0

while ($true) {
    $ts = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    try {
        $out = & $Py $Script --enrich-budget $EnrichBudget --enrich-frontiers $EnrichFrontiers --backfill-budget $BackfillBudget 2>&1 | Out-String
        $compact = ($out -replace "`r?`n", " ").Trim()
        if ($compact.Length -gt 600) { $compact = $compact.Substring(0, 600) + "..." }
        Add-Content -Path $Log -Value "[$ts] [LTS] $compact" -Encoding UTF8
    } catch {
        Add-Content -Path $Log -Value "[$ts] [LTS] ERROR: $_" -Encoding UTF8
    }

    if (($iter % $PlatformEveryCycles) -eq 0 -and (Test-Path $Plat)) {
        $ts2 = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
        try {
            $out2 = & $Py $Plat 2>&1 | Out-String
            $compact2 = ($out2 -replace "`r?`n", " ").Trim()
            if ($compact2.Length -gt 600) { $compact2 = $compact2.Substring(0, 600) + "..." }
            Add-Content -Path $Log -Value "[$ts2] [PLATFORMS] $compact2" -Encoding UTF8
        } catch {
            Add-Content -Path $Log -Value "[$ts2] [PLATFORMS] ERROR: $_" -Encoding UTF8
        }
    }
    $iter++

    # Keep log bounded to last 300 lines
    try {
        $lines = Get-Content -Path $Log -Tail 300 -ErrorAction SilentlyContinue
        if ($lines) { Set-Content -Path $Log -Value $lines -Encoding UTF8 }
    } catch {}
    Start-Sleep -Seconds ($IntervalMinutes * 60)
}
