param(
    [int]$X1, [int]$Y1, [int]$X2, [int]$Y2,
    [string]$Shot = 'drag.png',
    [int]$WaitAfter = 2000
)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class D2 {
    [DllImport("user32.dll")] public static extern bool SetCursorPos(int x, int y);
    [DllImport("user32.dll")] public static extern void mouse_event(uint f, uint dx, uint dy, uint d, IntPtr e);
}
'@
function MoveTo($x, $y) { [void][D2]::SetCursorPos($x, $y); Start-Sleep -Milliseconds 15 }

MoveTo $X1 $Y1
Start-Sleep -Milliseconds 250
[D2]::mouse_event(0x0002, 0, 0, 0, [IntPtr]::Zero)
Start-Sleep -Milliseconds 200
$steps = 25
for ($i = 1; $i -le $steps; $i++) {
    $x = [int]($X1 + ($X2 - $X1) * $i / $steps)
    $y = [int]($Y1 + ($Y2 - $Y1) * $i / $steps)
    MoveTo $x $y
    Start-Sleep -Milliseconds 20
}
Start-Sleep -Milliseconds 300
[D2]::mouse_event(0x0004, 0, 0, 0, [IntPtr]::Zero)
Start-Sleep -Milliseconds $WaitAfter

$b = [System.Windows.Forms.SystemInformation]::VirtualScreen
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen(0, 0, 0, 0, $bmp.Size)
$path = Join-Path 'C:\Users\zqw54\Documents\deepseek-harness\default-workspace\wt2014' $Shot
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Host "dragged ($X1,$Y1) -> ($X2,$Y2) : $path"

