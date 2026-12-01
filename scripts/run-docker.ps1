param(
    [switch]$WithN8n,
    [switch]$Down
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Push-Location $Root
try {
    if ($Down) {
        docker compose --profile n8n down
    } elseif ($WithN8n) {
        docker compose --profile n8n up -d --build
    } else {
        docker compose up -d --build
    }
} finally {
    Pop-Location
}
