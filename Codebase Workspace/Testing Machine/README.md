# Testing Machine

Yeh Docker-based isolated Linux environment hai. Windows 11 par VS Code ke saath use hota hai.

## Start (Windows)

Docker Desktop install aur running hona chahiye. Phir PowerShell mein is folder mein ja kar:

```powershell
.\Start-TestingMachine.ps1
```

Yeh script Docker check karegi, container build/start karegi aur Python verify karegi.

## Stop

```powershell
.\Stop-TestingMachine.ps1
```

## VS Code

Is repository ko VS Code mein open rakhein. Testing Machine ka shared workspace `Workspace/` folder hai; test projects `Test Projects/` mein aur outputs `Test Results/` mein rahenge.

## Isolation

Container ko host filesystem ka unrestricted access ya Docker socket nahi diya gaya. Sirf is Testing Machine ke designated folders mount hote hain.

## Current stage

Yeh setup machine ko start aur verify karta hai. Intelligent Agent ki isolated test copy, automatic GitHub sync, MCP connection, 25-Engineer workflow tests aur QA readiness gates abhi implement aur verify karne baqi hain. Container ka actual start Windows host par Docker Desktop ke through hi ho sakta hai; GitHub update se tumhare PC par container remotely start nahi hota.
