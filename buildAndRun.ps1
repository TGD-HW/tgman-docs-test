# Regenerate the tables from tables\*.xlsx, then serve both languages
Set-Location -Path "$PSScriptRoot\tables"
python readXLSXmakeMDautomate.py
if ($LASTEXITCODE -ne 0) { Write-Host "Table generation failed."; pause; exit 1 }
Set-Location -Path $PSScriptRoot
python tools\site.py serve
