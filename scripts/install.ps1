#Requires -Version 5.1
<#
.SYNOPSIS
  Install the thinking-pattern skills/prompts.
.EXAMPLE
  .\scripts\install.ps1                      # Copilot, both languages
  .\scripts\install.ps1 -Target all -Lang en
#>
param(
    [ValidateSet('copilot', 'claude', 'gemini', 'antigravity', 'all')] [string] $Target = 'copilot',
    [ValidateSet('id', 'en', 'both')] [string] $Lang = 'both',
    [string] $HomeDir = $HOME
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
$skills = switch ($Lang) { 'id' { @('pola-pikir') } 'en' { @('thinking-pattern') } default { @('pola-pikir', 'thinking-pattern') } }

function Install-Skills([string] $dest) {
    foreach ($s in $skills) {
        $to = Join-Path $dest $s
        New-Item -ItemType Directory -Force $to | Out-Null
        Copy-Item (Join-Path $repo "skills\$s\SKILL.md") $to -Force
        Write-Host "OK  skill '$s' -> $to"
    }
}

function Install-Gemini {
    $promptLang = if ($Lang -eq 'id') { 'id' } else { 'en' }
    $dir = Join-Path $HomeDir '.gemini'
    $file = Join-Path $dir 'GEMINI.md'
    New-Item -ItemType Directory -Force $dir | Out-Null
    $begin = '<!-- thinking-pattern:begin -->'; $end = '<!-- thinking-pattern:end -->'
    $old = if (Test-Path $file) { Get-Content $file -Raw } else { '' }
    if ($old -match [regex]::Escape($begin)) {
        $old = [regex]::Replace($old, "(?s)\r?\n?$([regex]::Escape($begin)).*?$([regex]::Escape($end))", '')
    }
    $body = Get-Content (Join-Path $repo "prompts\system-prompt.$promptLang.md") -Raw
    Set-Content $file ($old.TrimEnd() + "`n`n$begin`n$($body.Trim())`n$end`n").TrimStart() -Encoding UTF8
    Write-Host "OK  prompt ($promptLang) -> $file"
}

if ($Target -in 'copilot', 'all') { Install-Skills (Join-Path $HomeDir '.copilot\skills') }
if ($Target -in 'claude', 'all') { Install-Skills (Join-Path $HomeDir '.claude\skills') }
if ($Target -in 'antigravity', 'all') { Install-Skills (Join-Path $HomeDir '.gemini\config\skills') }
if ($Target -in 'gemini', 'all') { Install-Gemini }
