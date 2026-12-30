@echo off
title Story maps
set "SITE=%~dp0"
set "SELF=%~f0"
powershell -NoProfile -Command "Invoke-Expression ((Get-Content -Raw -LiteralPath $env:SELF) -split '(?m)^#SCRIPT#\r?$')[-1]"
echo.
pause
exit /b
#SCRIPT#
$ErrorActionPreference = 'Stop'
# Only these files can be opened from other devices.
$allowed = @{ '/' = 'index.html'; '/index.html' = 'index.html'; '/marvel-multiverse.html' = 'marvel-multiverse.html'; '/star-wars.html' = 'star-wars.html'; '/nintendo.html' = 'nintendo.html'; '/zelda-timeline.html' = 'zelda-timeline.html'; '/disney.html' = 'disney.html'; '/star-wars-clone-wars.html' = 'star-wars-clone-wars.html'; '/star-wars-bad-batch.html' = 'star-wars-bad-batch.html'; '/star-wars-rebels.html' = 'star-wars-rebels.html' }
$types = @{ '.html' = 'text/html; charset=utf-8' }

if (-not (Test-Path -LiteralPath (Join-Path $env:SITE 'index.html'))) {
  Write-Host 'index.html is missing. Unzip the whole folder first, then run this again.'
  return
}

# Find this PC's Wi-Fi address. Nothing is sent.
$ip = $null
try {
  $u = New-Object Net.Sockets.UdpClient
  $u.Connect('8.8.8.8', 53)
  $ip = $u.Client.LocalEndPoint.Address.ToString()
  $u.Close()
} catch { }

$server = $null
foreach ($port in 8000..8010) {
  try {
    $server = New-Object Net.Sockets.TcpListener ([Net.IPAddress]::Any), $port
    $server.Start()
    break
  } catch { $server = $null }
}
if (-not $server) { Write-Host 'Could not start: ports 8000 to 8010 are all in use.'; return }

Write-Host ''
Write-Host '  The story maps are running.'
Write-Host ''
if ($ip) { Write-Host "  On your phone (same Wi-Fi):  http://${ip}:$port" -ForegroundColor Green }
else { Write-Host '  No network found. Connect this PC to your Wi-Fi and run this again.' }
Write-Host "  On this PC:                  http://localhost:$port"
Write-Host ''
Write-Host '  Keep this window open. Close it to stop.'

try {
  while ($true) {
    if (-not $server.Pending()) { Start-Sleep -Milliseconds 30; continue }
    $c = $server.AcceptTcpClient()
    try {
      $c.ReceiveTimeout = 1000
      $c.SendTimeout = 15000
      $s = $c.GetStream()
      $r = New-Object IO.StreamReader $s
      $first = $r.ReadLine()
      while ($first -and $r.ReadLine()) { }
      if ($first) {
        $path = ($first -split ' ')[1] -replace '\?.*$', ''
        $name = $allowed[$path]
        $file = if ($name) { Join-Path $env:SITE $name }
        if ($file -and (Test-Path -LiteralPath $file)) {
          $body = [IO.File]::ReadAllBytes($file)
          $head = "HTTP/1.1 200 OK`r`nContent-Type: $($types[[IO.Path]::GetExtension($file)])`r`n"
        } else {
          $body = [Text.Encoding]::ASCII.GetBytes('Not found')
          $head = "HTTP/1.1 404 Not Found`r`nContent-Type: text/plain`r`n"
        }
        $h = [Text.Encoding]::ASCII.GetBytes($head + "Content-Length: $($body.Length)`r`nCache-Control: no-cache`r`nConnection: close`r`n`r`n")
        $s.Write($h, 0, $h.Length)
        if (-not $first.StartsWith('HEAD')) { $s.Write($body, 0, $body.Length) }
        $s.Flush()
      }
    } catch { } finally { $c.Close() }
  }
} finally { $server.Stop() }
