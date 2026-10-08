param([string]$Rom, [string]$Out, [int]$Wait = 25)
$s = Split-Path $MyInvocation.MyCommand.Path
Get-Process melonDS -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Process "C:\Users\Nathan\scoop\apps\melonds\current\melonDS.exe" -ArgumentList "`"$Rom`""
Start-Sleep $Wait
& "$s\shot.ps1" -Out $Out
Get-Process melonDS -ErrorAction SilentlyContinue | Stop-Process -Force
