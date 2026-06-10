[Setup]
AppName=Network Vision
AppVersion=0.1.0
DefaultDirName={pf32}\Network Vision
DefaultGroupName=Network Vision
AllowNoIcons=yes
OutputBaseFilename=NetworkVisionSetup
Compression=lzma
SolidCompression=yes

[Files]
Source: "dist\NetworkVision.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "install\npcap_check.ps1"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Network Vision"; Filename: "{app}\NetworkVision.exe"
Name: "{commondesktop}\Network Vision"; Filename: "{app}\NetworkVision.exe"; Tasks: desktopicon

[Run]
Filename: "powershell.exe"; Parameters: "-ExecutionPolicy Bypass -File \"{app}\npcap_check.ps1\""; Flags: runhidden shellexec
