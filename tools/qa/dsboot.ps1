param([string]$Rom, [string]$Movie, [string]$Prefix, [int[]]$At)
$s = Split-Path $MyInvocation.MyCommand.Path
$exe = "H:\translation\tokyo-majin-gakuen-kenpuuchou\tools\desmume\DeSmuME-VS2022-x64-Release.exe"
Get-Process DeSmuME* -ErrorAction SilentlyContinue | Stop-Process -Force
$p = Start-Process $exe -ArgumentList "--play-movie `"$Movie`" `"$Rom`"" -PassThru
$t0 = Get-Date
foreach ($t in $At) {
  $wait = $t - ((Get-Date) - $t0).TotalSeconds; if ($wait -gt 0) { Start-Sleep -Milliseconds ([int]($wait * 1000)) }
  & "$s\shot.ps1" -Out "$s\$Prefix-$t.png" -Name DeSmuME-VS2022-x64-Release | Out-Null
}
Get-Process DeSmuME* -ErrorAction SilentlyContinue | Stop-Process -Force
"done"
