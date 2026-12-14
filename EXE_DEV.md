# Set up an exe.dev VM

Paste the following into Shelley on a new Ubuntu VM.

```text
Set up this VM for development as the normal login user. Use sudo only for system setup. Stop and report any failed install or file conflict.

1. Create ~/Developer and use it as the working directory for new projects. Leave ~/projects and its contents untouched. Finish in ~/Developer.
2. Clone https://github.com/ewhitling/eww-kit.git into ~/Developer/eww. If the destination exists, reuse it only if it is a clean checkout of main from that repository. Otherwise stop and ask.
3. From ~/Developer/eww run sh setup.sh. This installs uv and the base tools, sets up eww, and attempts to switch the login shell to zsh. Use a fresh login shell for the remaining checks.
4. Install only missing tools. Use the official Linux installers:
   Pi: curl -fsSL https://pi.dev/install.sh | sh
   Rex: curl -fsSL https://pkgs.superlogical.com/rex/install.sh | sh
5. Configure persistent Rex with embedded Tailscale.

   As exedev, never root:
   export XDG_RUNTIME_DIR="/run/user/$(id -u)"
   rex server install

   Configure a persistent systemd user drop-in for rex.service
   that preserves the existing ExecStart arguments and adds
   --tailscale.

   Enable BOTH rex.service and rex.socket at boot.
   Verify user lingering is enabled.

   For a fresh installation, start Rex with the new configuration
   before creating any sessions. Never restart an existing Rex
   server with active sessions without permission.

   Use Rex's embedded Tailscale exclusively:
   - Use rex-<vm-name> as the node hostname on first enrollment.
   - Keep access restricted to the node owner.
   - Do not install or enable host-level Tailscale.
   - Do not enable Tailscale SSH, Funnel or Serve.
   - Do not expose public Rex ports.
   - Preserve native exe.dev SSH access.
   - Use interactive browser authentication, not reusable keys.
   - Present the authentication URL and wait for confirmation
     if enrollment is required.

   Verify:
   - rex server status
   - systemctl --user is-enabled rex.service rex.socket
   - loginctl show-user exedev -p Linger
   - Effective ExecStart contains --tailscale.
   - Embedded Tailscale is running.
   - allow_tailnet_members is false.

   Report any failed checks. Do not reboot to test persistence.
6. Run rex skill setup --agent pi. Leave other agents alone. Check rex ls. If no work session exists, run rex new work -c ~/Developer. Confirm rex ls shows work.
7. In a fresh zsh login shell, run uv --version, pi --version, rex version, rex skill status, and eww doctor. Confirm Pi's Rex skill is current and the Pi path guard is installed. Pi has no Rex hook.
8. Report the SSH address as ssh://<vm-name>.exe.xyz using the VM name from hostname. Report the checkout path, tool versions, failed checks, warnings, and any manual steps left. Missing optional tools or a private vault are not requests to install or configure them.

The default exe.dev ~/.claude/CLAUDE.md symlink pointing to
~/.config/shelley/AGENTS.md may be backed up and replaced by
eww install. Preserve its original target and report the backup
location. Stop on any other unexpected file conflict.

Before finishing, perform a read-only security audit.

Report:
- Listening network services and their bind addresses.
- Rex authentication and access restrictions.
- Tailscale configuration and effective SSH access.
- Whether the VM could access other personal tailnet devices.
- Passwordless sudo privileges.
- Persistence across reboots.
- Any unverified security assumptions.

Do not change firewall rules, tailnet policies, SSH settings,
credentials, or existing access mechanisms without approval.

Distinguish public internet exposure from private tailnet access.
Never report an unverified security property as confirmed.
```

## Connect from Rex on iPhone

1. In Settings > Remote Hosts > SSH Key, create a key. Add only its public key to your existing exe.dev account.
2. Add the SSH address Shelley reported as a remote host. Verify the host key before accepting it.
3. Open `work`. Run `pwd` to confirm the new session starts in `~/Developer`. Run `echo $$` to see the shell process ID.
4. Disconnect without exiting the shell. Reconnect to the same terminal and repeat `echo $$`. The ID should match.

The server starts again after a VM reboot. Running shells and agents do not survive a reboot.

Sources: [exe.dev Rex setup](https://exe.dev/deploy/rex), [Rex on Linux](https://www.superlogical.com/rex/docs/linux/installation), [Rex iOS settings](https://www.superlogical.com/rex/docs/reference/ios-settings).
