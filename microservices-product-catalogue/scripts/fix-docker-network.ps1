<#
PowerShell helper to diagnose and optionally apply Docker networking fixes

Usage examples:
  # Run diagnostics only
  .\scripts\fix-docker-network.ps1 -RunDiagnostics

  # Set Docker daemon DNS (requires Admin) and restart Docker service
  .\scripts\fix-docker-network.ps1 -SetDns -DnsServers "1.1.1.1,8.8.8.8" -RestartDocker

  # Set HTTP/HTTPS proxy environment variables (requires Admin to persist)
  .\scripts\fix-docker-network.ps1 -SetProxy -HttpProxy "http://proxy:3128" -HttpsProxy "http://proxy:3128"

The script will not change anything without explicit flags.
It prints the commands it would run and asks for confirmation where needed.

Note: Restarting Docker Desktop may require manual confirmation or admin rights.

param(
    [switch]$RunDiagnostics,
    [switch]$SetDns,
    [string]$DnsServers = "1.1.1.1,8.8.8.8",
    [switch]$SetProxy,
    [string]$HttpProxy,
    [string]$HttpsProxy,
    [switch]$RestartDocker
)

function Test-IPv4Tls {
    Write-Host "Testing TLS to auth.docker.io using IPv4..."
    try {
        & curl.exe -v --ipv4 https://auth.docker.io/token 2>&1 | Out-String
    } catch {
        Write-Host "curl failed: $_"
    }
}

function Test-TCP443 {
    param($host)
    Write-Host "Testing TCP connectivity to $host:443"
    Test-NetConnection -ComputerName $host -Port 443 -InformationLevel Detailed
}

function Ensure-DaemonJson {
    param($dnsArray)
    $daemonPath = 'C:\ProgramData\Docker\config\daemon.json'
    if (!(Test-Path -Path (Split-Path $daemonPath))) {
        New-Item -ItemType Directory -Path (Split-Path $daemonPath) -Force | Out-Null
    }

    $content = @{}
    if (Test-Path $daemonPath) {
        try {
            $content = Get-Content $daemonPath -Raw | ConvertFrom-Json
        } catch {
            Write-Host "Existing daemon.json is invalid JSON. Backing up and overwriting." -ForegroundColor Yellow
            Copy-Item $daemonPath "${daemonPath}.bak_$(Get-Date -Format yyyyMMddHHmmss)" -Force
            $content = @{}
        }
    }

    $content.dns = $dnsArray
    $json = $content | ConvertTo-Json -Depth 5
    Write-Host "Will write the following to $daemonPath:`n$json" -ForegroundColor Cyan
    $confirm = Read-Host "Proceed to write daemon.json? (Y/N)"
    if ($confirm -match '^[Yy]') {
        $json | Out-File -FilePath $daemonPath -Encoding UTF8
        Write-Host "daemon.json updated."
        return $true
    }
    return $false
}

function Set-ProxyEnv {
    param($http, $https)
    if ($http) {
        Write-Host "Will set HTTP_PROXY=$http (via setx)"
    }
    if ($https) {
        Write-Host "Will set HTTPS_PROXY=$https (via setx)"
    }
    $confirm = Read-Host "Proceed to set environment variables (requires shell restart)? (Y/N)"
    if ($confirm -match '^[Yy]') {
        if ($http) { setx HTTP_PROXY $http }
        if ($https) { setx HTTPS_PROXY $https }
        Write-Host "Proxy environment variables set. You may need to restart Docker Desktop and your shell."
    }
}

function Restart-DockerService {
    Write-Host "Attempting to restart Docker service(s). This may require Admin rights."
    $services = @('com.docker.service','Docker Desktop Service','docker')
    foreach ($s in $services) {
        if (Get-Service -Name $s -ErrorAction SilentlyContinue) {
            Write-Host "Restarting service: $s"
            try { Restart-Service -Name $s -Force -ErrorAction Stop; Start-Sleep -Seconds 5; Write-Host "$s restarted." } catch { Write-Host "Failed to restart $s: $_" }
        }
    }
    Write-Host "If Docker Desktop is running as an app, you may need to restart it manually."
}

if ($RunDiagnostics) {
    Test-IPv4Tls
    Test-TCP443 -host 'registry-1.docker.io'
    Write-Host "You can also run: docker pull node:20-bullseye" -ForegroundColor Green
}

if ($SetDns) {
    $dnsArr = $DnsServers.Split(',') | ForEach-Object { $_.Trim() }
    $ok = Ensure-DaemonJson -dnsArray $dnsArr
    if ($ok -and $RestartDocker) { Restart-DockerService }
}

if ($SetProxy) {
    if (-not $HttpProxy -and -not $HttpsProxy) {
        $HttpProxy = Read-Host "Enter HTTP proxy (e.g. http://proxy:3128) or leave blank"
        $HttpsProxy = Read-Host "Enter HTTPS proxy (or leave blank)"
    }
    Set-ProxyEnv -http $HttpProxy -https $HttpsProxy
    if ($RestartDocker) { Restart-DockerService }
}

Write-Host "Done. Review above output for next steps." -ForegroundColor Magenta
