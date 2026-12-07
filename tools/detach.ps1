# Start a long run (e.g. a tour) outside the calling worker's job object, so it outlives
# the worker's console. Start-Process -WindowStyle Hidden still died with the worker (session 23).
# Usage: pwsh tools/detach.ps1 work\qa\tour\lin1.log tools/tour.py -j 3 --pre lin- --linear
param([Parameter(Mandatory)][string]$Log, [Parameter(ValueFromRemainingArguments)][string[]]$PyArgs)
$root = Split-Path $PSScriptRoot -Parent
$cmd = "cmd.exe /c .venv\Scripts\python.exe -X utf8 $($PyArgs -join ' ') >> $Log 2>&1"
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; CurrentDirectory = $root }
"pid $($r.ProcessId) rc $($r.ReturnValue): $cmd"
