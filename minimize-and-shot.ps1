param([string]$Shot = 'shot.png', [int]$Wait = 600)
Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @'
using System;using System.Text;using System.Runtime.InteropServices;
public class WMM {
 [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f,IntPtr l);
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
 [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h,StringBuilder s,int m);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int c);
 public delegate bool EnumProc(IntPtr h,IntPtr l);
}
'@
$script:targets=@()
$cb=[WMM+EnumProc]{ param($h,$l)
  if([WMM]::IsWindowVisible($h)){
    $sb=New-Object System.Text.StringBuilder 300; [void][WMM]::GetWindowText($h,$sb,300)
    $t=$sb.ToString()
    if($t -like '*DeepSeek Harness*' -or $t -like '*dsh*'){ $script:targets += $h }
  }
  return $true }
[void][WMM]::EnumWindows($cb,[IntPtr]::Zero)
foreach($h in $script:targets){ [void][WMM]::ShowWindow($h,6) }
Start-Sleep -Milliseconds $Wait
$b=[System.Windows.Forms.SystemInformation]::VirtualScreen
$bmp=New-Object System.Drawing.Bitmap $b.Width,$b.Height
$g=[System.Drawing.Graphics]::FromImage($bmp); $g.CopyFromScreen(0,0,0,0,$bmp.Size)
$p=Join-Path 'C:\Users\zqw54\Documents\deepseek-harness\default-workspace\wt2014' $Shot
$bmp.Save($p,[System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose(); $bmp.Dispose()
Write-Host "minimized $($script:targets.Count) window(s); shot $p"
