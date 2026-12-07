param([int]$X, [int]$Y, [string]$Shot = 'ri.png', [int]$Wait = 1500)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class RI {
    [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X; public int Y; }
    [DllImport("user32.dll")] public static extern bool GetCursorPos(out POINT p);
    [DllImport("user32.dll")] public static extern void mouse_event(uint f, int dx, int dy, uint d, IntPtr e);
}
'@
$p = New-Object RI+POINT
[void][RI]::GetCursorPos([ref]$p)
$dx = $X - $p.X
$dy = $Y - $p.Y
$steps = 20
for ($i = 1; $i -le $steps; $i++) {
    [RI]::mouse_event(0x0001, [int]($dx / $steps), [int]($dy / $steps), 0, [IntPtr]::Zero)
    Start-Sleep -Milliseconds 20
}
Start-Sleep -Milliseconds 400
[RI]::mouse_event(0x0002, 0, 0, 0, [IntPtr]::Zero)
Start-Sleep -Milliseconds 80
[RI]::mouse_event(0x0004, 0, 0, 0, [IntPtr]::Zero)
Start-Sleep -Milliseconds $Wait
$b = [System.Windows.Forms.SystemInformation]::VirtualScreen
$bmp = New-Object System.Drawing.Bitmap $b.Width, $b.Height
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen(0, 0, 0, 0, $bmp.Size)
$p2 = Join-Path 'C:\Users\zqw54\Documents\deepseek-harness\default-workspace\wt2014' $Shot
$bmp.Save($p2, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
[void][RI]::GetCursorPos([ref]$p)
Write-Host "moved to $($p.X),$($p.Y) then clicked; shot $p2"
