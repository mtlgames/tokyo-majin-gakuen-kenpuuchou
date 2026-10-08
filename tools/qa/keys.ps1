# usage: keys.ps1 -Seq "x,wait500,enter,..."  ; keys hold 120ms via keybd_event
param([string]$Seq)
Add-Type @"
using System; using System.Runtime.InteropServices;
public class K { [DllImport("user32.dll")] public static extern void keybd_event(byte vk, byte scan, uint f, UIntPtr e);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern uint MapVirtualKey(uint c, uint t); }
"@
$vk = @{ x=0x58; z=0x5A; a=0x41; s=0x53; q=0x51; w=0x57; enter=0x0D; shift=0x10; up=0x26; down=0x28; left=0x25; right=0x27 }
$p = Get-Process melonDS | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
[K]::SetForegroundWindow($p.MainWindowHandle) | Out-Null; Start-Sleep -Milliseconds 300
foreach ($t in $Seq.Split(',')) {
  if ($t -like 'wait*') { Start-Sleep -Milliseconds ([int]$t.Substring(4)); continue }
  $c = [byte]$vk[$t]; $sc = [byte][K]::MapVirtualKey($c, 0)
  [K]::keybd_event($c, $sc, 0, [UIntPtr]::Zero); Start-Sleep -Milliseconds 120
  [K]::keybd_event($c, $sc, 2, [UIntPtr]::Zero); Start-Sleep -Milliseconds 250
}
"sent $Seq"
