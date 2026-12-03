# Publica el frontend en GitHub Pages (rama gh-pages)
# Uso: powershell -File scripts/publish-pages.ps1
$ErrorActionPreference = 'Stop'
$repo = 'Eljosek/turing-lab'
$root = Split-Path -Parent $PSScriptRoot

# 1. token del credential manager de git
$cred = "protocol=https`nhost=github.com`n`n" | git credential fill
$tok = (($cred | Where-Object { $_ -like 'password=*' }) -replace '^password=', '')
if (-not $tok) { throw 'No se encontro token de GitHub en el credential manager' }

$h = @{ Authorization = "Bearer $tok"; Accept = 'application/vnd.github+json'; 'X-GitHub-Api-Version' = '2022-11-28' }

# 2. construir el frontend con la ruta del subdirectorio
Push-Location "$root\frontend"
$env:BASE_PATH = '/turing-lab/'
npm run build
Pop-Location

# 3. rama gh-pages desde main
$mainSha = (Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/ref/heads/main" -Headers $h).object.sha
try {
  Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/git/refs" -Method Post -Headers $h -Body (@{ ref = 'refs/heads/gh-pages'; sha = $mainSha } | ConvertTo-Json) | Out-Null
  Write-Host 'Rama gh-pages creada'
} catch {
  Write-Host 'La rama gh-pages ya existe'
}

# 4. subir los archivos de dist
$files = Get-ChildItem "$root\frontend\dist" -Recurse -File
foreach ($f in $files) {
  $rel = $f.FullName.Replace("$root\frontend\dist\", '').Replace('\', '/')
  $b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($f.FullName))
  $body = @{ message = "Publicar frontend en GitHub Pages: $rel"; content = $b64; branch = 'gh-pages' } | ConvertTo-Json
  # sha existente si el archivo ya esta
  try {
    $ex = Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/contents/$rel`?ref=gh-pages" -Headers $h
    $body = @{ message = "Publicar frontend en GitHub Pages: $rel"; content = $b64; branch = 'gh-pages'; sha = $ex.sha } | ConvertTo-Json
  } catch { }
  Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/contents/$rel" -Method Put -Headers $h -Body $body | Out-Null
  Write-Host "  subido $rel"
}

# 5. activar Pages
try {
  Invoke-RestMethod -Uri "https://api.github.com/repos/$repo/pages" -Method Post -Headers $h -Body (@{ source = @{ branch = 'gh-pages'; path = '/' } } | ConvertTo-Json) | Out-Null
  Write-Host 'GitHub Pages activado'
} catch {
  Write-Host "Pages: $($_.Exception.Message)"
}

Write-Host ''
Write-Host 'URL: https://eljosek.github.io/turing-lab/'
