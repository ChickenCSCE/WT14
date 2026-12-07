# Ensure the old client starts in Simplified Chinese.
# The 1.43 build ships complete Chinese text in lang/*.csv (column "<Chinese>")
# but the in-game language dropdown is built from localization.blk "full_translation",
# which does not list Chinese. Writing the config key directly bypasses the dropdown.
$game = 'D:\WT143\game'
$config = Join-Path $game 'config.blk'

if (-not (Test-Path $config)) {
    Write-Host "config.blk not found: $config"
    exit 1
}

$text = Get-Content -LiteralPath $config -Raw -Encoding utf8
if ($text -match '(?m)^language:t=') {
    $updated = [regex]::Replace($text, '(?m)^language:t=.*$', 'language:t="Chinese"')
    if ($updated -ne $text) {
        [System.IO.File]::WriteAllText($config, $updated, (New-Object System.Text.UTF8Encoding $false))
        Write-Host 'Set language:t="Chinese" in config.blk (replaced existing key).'
    } else {
        Write-Host 'config.blk already asks for Chinese.'
    }
} else {
    [System.IO.File]::WriteAllText($config, 'language:t="Chinese"' + "`r`n" + $text, (New-Object System.Text.UTF8Encoding $false))
    Write-Host 'Added language:t="Chinese" to config.blk.'
}
