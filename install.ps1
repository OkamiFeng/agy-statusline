# ─────────────────────────────────────────────────────────────────────────────
#  agy-statusline  —  One-click installer (PowerShell / Windows)
#  Installs statusline.py into %USERPROFILE%\.gemini\antigravity-cli\ and
#  patches settings.json automatically.
# ─────────────────────────────────────────────────────────────────────────────
#Requires -Version 5.1
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$RepoDir    = Split-Path -Parent $MyInvocation.MyCommand.Path
$TargetDir  = Join-Path $env:USERPROFILE '.gemini\antigravity-cli'
$ScriptFile = Join-Path $TargetDir 'statusline.py'
$SettingsFile = Join-Path $TargetDir 'settings.json'

function Write-Info    { param($msg) Write-Host "[info]  $msg" -ForegroundColor Cyan }
function Write-Success { param($msg) Write-Host "[ok]    $msg" -ForegroundColor Green }
function Write-Warn    { param($msg) Write-Host "[warn]  $msg" -ForegroundColor Yellow }
function Write-Err     { param($msg) Write-Host "[error] $msg" -ForegroundColor Red; exit 1 }

# ── 1. Check Python ───────────────────────────────────────────────────────
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Err "Python is required but not found. Please install Python 3 and add it to PATH."
}

# ── 2. Ensure target directory ────────────────────────────────────────────
if (-not (Test-Path $TargetDir)) {
    Write-Warn "Target directory not found: $TargetDir"
    Write-Warn "Creating directory..."
    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
}

# ── 3. Copy script ────────────────────────────────────────────────────────
Write-Info "Installing statusline.py → $ScriptFile"
Copy-Item -Path (Join-Path $RepoDir 'statusline.py') -Destination $ScriptFile -Force
Write-Success "statusline.py copied."

# ── 4. Patch settings.json ───────────────────────────────────────────────
$CommandValue = "python $($ScriptFile -replace '\\', '/')"

if (-not (Test-Path $SettingsFile)) {
    Write-Warn "settings.json not found; creating a new one."
    $newSettings = @{
        statusLine = @{
            type    = "command"
            command = $CommandValue
            enabled = $true
        }
    }
    $newSettings | ConvertTo-Json -Depth 4 | Set-Content -Path $SettingsFile -Encoding UTF8
    Write-Success "Created $SettingsFile"
} else {
    $settings = Get-Content $SettingsFile -Raw -Encoding UTF8 | ConvertFrom-Json

    if ($settings.PSObject.Properties.Name -contains 'statusLine') {
        Write-Warn "statusLine already exists in settings.json — skipping patch."
        Write-Warn "To update manually, set:"
        Write-Warn "  `"statusLine`": { `"type`": `"command`", `"command`": `"$CommandValue`", `"enabled`": true }"
    } else {
        Write-Info "Patching settings.json..."
        $settings | Add-Member -NotePropertyName 'statusLine' -NotePropertyValue @{
            type    = "command"
            command = $CommandValue
            enabled = $true
        }
        $settings | ConvertTo-Json -Depth 4 | Set-Content -Path $SettingsFile -Encoding UTF8
        Write-Success "settings.json patched."
    }
}

# ── 5. Done ───────────────────────────────────────────────────────────────
Write-Host ""
Write-Host "✦ Installation complete!" -ForegroundColor Green
Write-Host "  Script : $ScriptFile" -ForegroundColor Cyan
Write-Host "  Config : $SettingsFile" -ForegroundColor Cyan
Write-Host ""
Write-Host "Restart Antigravity CLI to activate the statusline."
