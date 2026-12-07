Add-Type -AssemblyName System.Windows.Forms, System.Drawing
$game = Get-Process aces -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $game) { Write-Host 'game not running'; exit 1 }
Write-Host "aces pid=$($game.Id) hwnd=$($game.MainWindowHandle) title='$($game.MainWindowTitle)'"
$shell = New-Object -ComObject WScript.Shell
$ok = $shell.AppActivate($game.Id)
Write-Host "AppActivate: $ok"
Start-Sleep -Milliseconds 800

Add-Type @'
using System;using System.Runtime.InteropServices;
public class HV2 { [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y); }
'@
[void][HV2]::SetCursorPos(181, 962)
Start-Sleep -Milliseconds 900
$b = [System.Windows.Forms.SystemInformation]::VirtualScreen
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen(0, 0, 0, 0, $bmp.Size)
$bmp.Save('C:\Users\zqw54\Documents\deepseek-harness\default-workspace\wt2014\hover2.png', [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Host 'saved hover2.png'
