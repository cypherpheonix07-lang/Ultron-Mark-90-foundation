# ULTRON MARK 90 on Native Windows

The native Windows deployment path supports the local API server, speech backend, desktop integration and optional scheduled-task service. The repository is private, so configure Git authentication for an account with access before cloning.

## Clone and install

From a regular PowerShell session:

```powershell
git clone https://github.com/cypherpheonix07-lang/Ultron-Mark-90.git
cd Ultron-Mark-90
.\deploy\windows\install.ps1 -SkipService
```

The deployment script checks Windows, Python, Git, uv and native build requirements, clones the repository into the configured local install directory, and installs the backend dependencies. You can also follow the manual steps in [Native Windows Setup](../../docs/getting-started/windows-native.md).

## Manual scheduled-task setup

If you skip service registration during install, you can register, inspect or remove the scheduled task with `ultron-service.ps1`:

```powershell
$srv = "$env:LOCALAPPDATA\Ultron\src\deploy\windows\ultron-service.ps1"

# install (idempotent — replaces existing)
powershell -ExecutionPolicy Bypass -File $srv install

# status
powershell -ExecutionPolicy Bypass -File $srv status

# remove
powershell -ExecutionPolicy Bypass -File $srv uninstall
```

## Loopback vs LAN-exposed

By default the scheduled task binds to `127.0.0.1` — reachable only from this machine, with no API key required. Do not expose the server to a LAN without a threat review and authentication.

For any intentional LAN deployment, configure a strong `OPENJARVIS_API_KEY`, restrict allowed origins, use TLS, and verify the authentication middleware and firewall rules. Do not assume that setting the bind host alone makes remote access safe.

## Related documentation

- [Native Windows Setup](../../docs/getting-started/windows-native.md)
- [PC Voice Assistant & Agent Setup](../../docs/getting-started/voice-assistant.md)
- [Security architecture](../../docs/architecture/security.md)
