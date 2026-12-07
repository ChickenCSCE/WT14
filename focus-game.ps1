Add-Type -AssemblyName System.Windows.Forms, System.Drawing
Add-Type @'
using System;using System.Text;using System.Runtime.InteropServices;
public class FG {
 [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc f,IntPtr l);
 [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h,IntPtr pid);
 [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
 [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h,StringBuilder s,int m);
 [DllImport("user32.dll")] public static extern int GetClassName(IntPtr h,StringBuilder s,int m);
 [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
 [DllImport("user32.dll")] public static extern bool BringWindowToTop(IntPtr h);
 [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h,int c);
 [DllImport("user32.dll")] public static extern bool AttachThreadInput(uint a,uint b,bool f);
 [DllImport("user32.dll")] public static extern uint GetCurrentThreadId();
 [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern bool SetCursorPos(int x,int y);
 [DllImport("user32.dll")] public static extern bool SetFocus(IntPtr h);
 public delegate bool EnumProc(IntPtr h,IntPtr l);
}
'@
$pid = (Get-Process aces -ErrorAction SilentlyContinue | Select-Object -First 1).Id
Write-Host "aces pid = $pid"
$script:list = @()
$cb = [FG+EnumProc]{
    param($h, $l)
    $wpid = 0
    [void][FG]::GetWindowThreadProcessId($h, [ref]$wpid)
    if ($wpid -eq $pid -and [FG]::IsWindowVisible($h)) {
        $t = New-Object System.Text.StringBuilder 300; [void][FG]::GetWindowText($h, $t, 300)
        $c = New-Object System.Text.StringBuilder 300; [void][FG]::GetClassName($h, $c, 300)
        $script:list += [pscustomobject]@{ Handle = $h; Title = $t.ToString(); Class = $c.ToString() }
    }
    return $true
}
[void][FG]::EnumWindows($cb, [IntPtr]::Zero)
$script:list | Format-Table -AutoSize | Out-String

$best = $script:list | Where-Object { $_.Class -like '*War*' -or $_.Title -like '*War Thunder*' } | Select-Object -First 1
if (-not $best) { $best = $script:list | Select-Object -First 1 }
Write-Host "target: $($best.Handle) class=$($best.Class) title=$($best.Title)"

$h = [IntPtr]$best.Handle
$fg = [FG]::GetForegroundWindow()
$fgTid = [FG]::GetWindowThreadProcessId($fg, [IntPtr]::Zero)
$tgTid = [FG]::GetWindowThreadProcessId($h, [IntPtr]::Zero)
[void][FG]::AttachThreadInput($fgTid, $tgTid, $true)
[void][FG]::ShowWindow($h, 9)
[void][FG]::BringWindowToTop($h)
[void][FG]::SetForegroundWindow($h)
[void][FG]::SetFocus($h)
[void][FG]::AttachThreadInput($fgTid, $tgTid, $false)
Start-Sleep -Milliseconds 700
Write-Host "foreground now: $([FG]::GetForegroundWindow()) (target $h)"
