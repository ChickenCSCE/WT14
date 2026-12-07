$game = 'D:\WT143\game'
$mine = @()
$unknown = @()
foreach ($p in @(Get-Process aces -ErrorAction SilentlyContinue)) {
    $path = $null
    try { $path = $p.Path } catch { }
    if (-not $path) { try { $path = $p.MainModule.FileName } catch { } }
    if ($path -and $path.StartsWith($game, 'OrdinalIgnoreCase')) { $mine += $p }
    elseif (-not $path) { $unknown += $p }
}
if ($mine.Count) {
    $mine | Stop-Process -Force
    Write-Host ("Closed {0} leftover game process(es) from this copy only." -f $mine.Count)
}
if ($unknown.Count) {
    Write-Host ("Warning: {0} aces.exe still running but the path could not be read. Close that window by hand if it belongs to this copy." -f $unknown.Count)
}
if (-not $mine.Count -and -not $unknown.Count) {
    Write-Host 'No leftover game processes.'
}
