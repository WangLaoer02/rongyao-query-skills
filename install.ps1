[CmdletBinding()]
param([switch]$Check, [switch]$Login)
$ErrorActionPreference = 'Stop'
if ($Check -and $Login) { throw 'Use -Check or -Login separately.' }
$python = $null
foreach ($cmd in @('py.exe','python.exe','python3.exe')) {
    $app = Get-Command $cmd -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (!$app) { continue }
    $prefix = @()
    if ($cmd -eq 'py.exe') { $prefix = @('-3') }
    $exe = $app.Source
    & $exe @prefix -c 'import sys; sys.exit(0 if sys.version_info >= (3,10) else 1)' 2>$null
    if ($LASTEXITCODE -eq 0) { $python = $exe; break }
}
if (!$python) { throw 'Python 3.10+ required. Install Python and reopen PowerShell.' }
function Invoke-RongyaoPython {
    & $python @prefix -X utf8 -B @args
    if ($LASTEXITCODE -ne 0) { throw 'Python step failed. See the message above.' }
}
$installer = Join-Path $PSScriptRoot 'install.py'
$tools = Join-Path $HOME '.codex\skills\rongyao-data-stack\scripts'
if ($Login) {
    Invoke-RongyaoPython (Join-Path $tools 'active_session_cli.py') backend-login
    exit 0
}
Invoke-RongyaoPython $installer --check
Invoke-RongyaoPython (Join-Path $PSScriptRoot 'windows_check.py')
if (!$Check) {
    Invoke-RongyaoPython $installer
    Invoke-RongyaoPython (Join-Path $HOME '.codex\skills\rongyao-material-performance\scripts\material_performance.py') export --period this-week --gid 193 --dry-run
}
