$npcapKey = 'HKLM:\SOFTWARE\Npcap'
$npcapInstalled = Test-Path $npcapKey
if ($npcapInstalled) {
    Write-Host "Npcap is already installed."
    exit 0
}

$installerUrl = "https://nmap.org/npcap/dist/npcap-1.71.exe"
$installerPath = "$env:TEMP\npcap-installer.exe"

Write-Host "Npcap is not installed. Downloading installer..."
Invoke-WebRequest -Uri $installerUrl -OutFile $installerPath
Start-Process -FilePath $installerPath -ArgumentList "/S" -Wait

if (Test-Path $npcapKey) {
    Write-Host "Npcap installation completed successfully."
    exit 0
}

Write-Host "Npcap installation failed or was not detected."
exit 1
