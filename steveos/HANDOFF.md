# SteveOS — Build 001a handoff

Date: December 1, 2026
Target: steven.gerbitz.org (separate optional portfolio page, not a replacement)
Status: standalone local HTML preview, not deployed.

## Approved direction
SteveOS 47.0 LTS (Lifetime Technical Support). Classic golden yellow (#ffcc00) on black CRT, subtle scanlines, readable text, short simulated boot, accessible/mobile-friendly controls. Taglines: “I'm not old. I'm backward compatible.” and “I work with technology, but I work for people.” No real shell or server execution.

## Build 001 scope
- Single offline HTML file, no external dependencies.
- Boot sequence, skip/reboot, optional CRT effects, basic commands, history navigation, tab completion, keyboard and touch quick commands.
- `help`, `ls`, `cat`, `man steve`, `pwd`, `whoami`, `uname`, `neofetch`, `history`, `date`, `clear`, `reboot`, `exit`.
- Easter egg: `cat gentoo.txt`, `sudo cat gentoo.txt`.
- A link back to the regular portfolio. No modifications to the existing website.
- Visual decision: restrained glow and scanlines with optional effects; no flickering of the full screen.

## Next steps (one build at a time)
1. Get visual approval and feedback on desktop and phone.
2. Implement virtual directories and navigation (`cd`, paths, `ls -la`, more files).
3. Implement read-only vi/nano simulations and manual navigation.
4. Simulated apt package manager, update/upgrade, fsck and other jokes.
5. Populate verified career/technology history, project links and accessible résumé navigation/download.
6. Test thoroughly and publish only after approval.

## Content to preserve for later builds
- FreeBSD (first Unix-like OS), working Jails with SSH/FTP for others; FreeBSD Rocks learning resource.
- Slackware, Red Hat, CentOS, Gentoo (partial, possibly X11), Arch (manual first, GUI installer later), Ubuntu, Linux Mint, Zorin; confirm any other distributions individually. Linux From Scratch is a future project, not completed experience.
- Windows 3.1, 3.11, 95, 98, ME, NT, Windows 2000 Server; NT and 2000 were the start of networking and Windows administration.
- BNC/coax Ethernet, AppleTalk, TCP/IP, NetBEUI; limited Token Ring, familiarity only with IPX/SPX. Avoid exaggerating experience.
- Web hosting experience at iPowerWeb and GoDaddy; Webmin, Usermin, Virtualmin, cPanel/WHM, Plesk, Apache, MySQL, PHP, phpMyAdmin, BIND, Sendmail, Postfix, ProFTPD, Mail-in-a-Box (short-lived). Confirm specific usage where needed.
- Key theme: encountered technologies at work and learned by experimenting at home.

## Build 001a — color refinement
- User approved exact terminal foreground #ffcc00. Adjusted prompt, output glow, cursor/LED, and near-black screen palette to match.
- No shell functionality changes; Build 002 remains virtual filesystem and navigation.
- Standalone preview only; live site unchanged.

## Build 002 — editable content filesystem
- User requested independent content editing and `ls` to list actual `.txt` files.
- Separate `index.html` and `content/` tree, 12 initial editable text files; `man steve` reads `content/man/steve.txt`.
- `ls`, `ls -la`, `cd`, `pwd`, `cat`, relative and home-relative paths, path completion and hidden entries. Empty directories are not indexed.
- Local folder picker requires user selection again to refresh. Optional Python local preview server scans files each time `ls` loads the index. Hosted static deployment requires regenerating `content/index.json` for new/renamed/deleted files; automate during existing deployment workflow when publishing. No live website changes.
- JS syntax and mocked DOM shell tests with real files passed; actual browser test blocked by environment navigation policy. User testing needed.
- Next: validate on user's browser, then simulated read-only VI and Nano. Keep yellow CRT #FFCC00 and existing content separate.

## GitHub repository installation
Build 002 files are being added under `steveos/` on the existing site repository, without changing the homepage or deployment configuration. The initial content index is included. Automatic hosted re-indexing and browser verification are still outstanding.

## Build 003 — installable editors
- No optional editor installed by default. apt/apt-get is part of the base shell. `sudo apt update`, `sudo apt install vi`, `sudo apt install nano`, `apt search`, `apt list --installed`, `sudo apt remove`, `sudo apt upgrade` supported. vim aliases vi.
- Package manifests and payloads live in packages/. Installation fetches payloads, copies their command descriptors and man pages into persistent browser-local virtual /usr/bin and /usr/share/man, and registers commands. `ls /usr/bin`, `which vi`, `cat /var/lib/dpkg/status` show state. This is not Debian apt or a native executable.
- Editors read public portfolio files without changing them. New .txt scratch files under /home/guest can be edited and saved locally in the browser. No real disk writes, server execution or GitHub writes from visitors. Browser storage availability determines persistence.
- CRT #ffcc00 and portfolio content preserved. Hosted indexing automation remains separate and unfinished. Actual browser verification outstanding.

## Build 003a — seamless command input
- Removed the browser focus rectangle and native input decoration from the terminal command field only. The native yellow caret and a brighter prompt indicate focus. Other interactive controls retain their focus outlines.
- No JavaScript, package, filesystem, or content changes; golden-yellow CRT preserved. Source comparison confirms the script is unchanged. Visual browser verification pending.

## Build 003b — terminal auto-focus
- Automatically focuses the borderless command field after desktop boot (including Skip boot) when the page has focus and no other control is active. Click/tap on non-interactive terminal areas focuses the command field, without scrolling the page or interfering with selection, editor controls, or right clicks. Mobile does not automatically launch its keyboard.
- Existing CRT appearance, packages, content and storage are unchanged. JavaScript syntax and ten mocked focus logic tests passed; physical browser/mobile verification remains outstanding.

## Backlog — approved ideas, not implemented
- Bash prompt customization: support `PS1` assignments and `export PS1`, including common Bash prompt escapes such as `\u`, `\h`, `\w`, `\W`, and `\$`. Provide a reset to the default prompt.
- Consider a browser-local editable `~/.bashrc` and safe `source ~/.bashrc` support to persist prompt preferences. Parse supported settings only; never execute arbitrary JavaScript or real shell commands.
- Keep the approved Build 003b terminal appearance and behavior unchanged until the next feature is selected. User requested backlog only for now.

### Core Unix text utilities — proposed next feature group
- `head` and `tail`: default 10 lines, support `-n NUMBER` and file arguments; consider `tail -f` later for simulated live logs.
- Related proposed utilities: `less`, `more`, `grep` (including `-i` and `-n`), `wc`, `sort`, `uniq`, `echo` and `find` against the virtual filesystem.
- Later: shell pipelines (`|`) and safe local redirection (`>`, `>>`), with portfolio files remaining read-only. Document which real Bash/GNU options are supported and include learning exercises.
- Backlog only; no application changes until a build is selected.

### Authentic startup and simulated recovery — proposed
- Expand boot into BIOS/POST, interactive GRUB-style menu with countdown, kernel/initramfs messages, filesystem mounts, service startup and optional guest login. Include fast/quiet/verbose modes, skip and accessible reduced-motion options; move boot messages into editable configuration where practical.
- Add a deliberately triggered, clearly simulated kernel panic screen (e.g. GRUB diagnostic option or hidden command), realistic console trace, humorous reason, and keyboard/touch reboot or recovery action. Never crash the browser, delete files, or alter installed packages; retain a route back to the normal portfolio.
- Optional GRUB Gentoo Easter egg; normal boot must remain reliable. Backlog only, no implementation yet.

### Shell authenticity, networking and hosting lab — proposed
- Completed in Build 003c: default unknown-command error now matches Bash: `bash: COMMAND: command not found`. Review other supported command output, exit statuses and errors against real Linux later. Keep help available separately.
- Optional browser networking packages: `curl`, `wget`, `lynx`, `dnsutils` (`dig`, `nslookup`), and optional custom `get`. Use real HTTP(S) Fetch and DNS-over-HTTPS where supported; respect CORS, safe URL handling, size/time limits and plain-text or sanitized rendering. Save downloads only into writable virtual paths. Clearly distinguish simulated ICMP/ping from HTTP timing. Any future backend proxy needs explicit security review, SSRF protection, access restrictions and rate limits; no unrestricted proxy.
- Simulated `apache2` package and local HTTP server: virtual `/etc/apache2`, `/var/www/html`, `/var/log/apache2`, virtual hosts, editable sandbox files, `systemctl` start/stop/restart/status, internal `curl`/`lynx http://localhost`, generated access/error logs, simulated HTTP status codes and service/permission/port failures. No real listener or server process; public portfolio files remain read-only.
- Future optional simulated troubleshooting labs for Apache, DNS, networking and permissions; other service ideas include BIND, FTP, SSH, cron and databases. Clearly label simulations and provide reset/recovery; no actual public network exposure.
- Backlog only. Keep current working build unchanged until a feature is selected.

## Build 003c — Bash unknown-command authenticity
- Removed the extra `. Type help.` suffix from the default unknown-command response. Updated title and visible build label to 003c. Editor-specific installation hints remain unchanged.
- Verified committed source contains the corrected default error. Live browser test pending. No other application behavior changed; networking, boot and utilities remain backlog only.

### Simulated Linux privileges and permissions — backlog
- User-reported bug in Build 003c: `guest@steve:~$ apt install nano` succeeds without sudo. Require simulated elevated privileges for apt/apt-get install, remove, update and upgrade; keep search and list available to guests. Match appropriate Debian apt permission-denied messages. Check each command in a chained command separately.
- Future permission model: guest/root identities, sudo, file and directory ownership/group/mode metadata, `chmod`, `chown`, `id`, and authentic permission-denied errors. Keep public portfolio files immutable even with simulated root privileges; never grant real OS or server access.
- Add regression tests for permitted read-only operations and denied unprivileged mutations, including checking that failed operations leave package and filesystem state unchanged.
- Backlog only; no implementation requested yet. Preserve Build 003c.

### Alternative shells and shell selection — backlog
- Keep Bash as the default. Consider installable browser-based shell packages for zsh, sh (POSIX-style), fish, ksh and tcsh. These are simulated implementations, not native executables.
- Support launching installed shells by name, nested shell sessions, `exit` to return to the parent shell, and `chsh -s /usr/bin/zsh` (or another installed shell) to change the browser-local default shell. Consider `$SHELL`, `/etc/shells` and shell-specific prompts, history and completion.
- Support appropriate local configuration files, including `~/.bashrc`, `~/.zshrc`, `~/.profile` and `~/.config/fish/config.fish`, using safe parsers for supported settings only.
- Share filesystem and command services across modular shell implementations; document supported syntax and differences from real shells. Start with zsh before considering additional shells. Preserve portfolio read-only boundaries and existing local data.
- Backlog only; no implementation requested. Build 003c remains unchanged.

### Virtual filesystem permissions and chroot — expanded backlog
- Extend the existing permissions model with `chmod` (numeric and symbolic modes), `chown`, `chgrp`, `umask`, `stat`, `ls -l`, `id`, and virtual users/groups. Enforce file read/write/execute and directory traversal/write permissions consistently across commands, editors, redirection, package management and services.
- Add simulated `chroot` after filesystem resolution and privilege enforcement are established. An elevated user can enter a virtual subtree as `/`, with a separate shell context; absolute paths, `..` and future symlinks resolve within that virtual root. `exit` returns to the parent shell. Test path resolution, nested contexts and denied operations. chroot changes apparent filesystem root, not ownership or permissions, and is not a complete security sandbox in real Linux.
- Future optional recovery/hosting exercises using chroot; consider a separate FreeBSD jail-inspired lab later. No native process execution or actual OS access; portfolio content remains immutable, including for simulated root. Backlog only; no application code changes.

## Portfolio analytics integration (no shell build change)
- Added the owner's GoatCounter tracking script to the active portfolio pages, including SteveOS. Site code: `stevengerbitz`; tracking endpoint: `https://stevengerbitz.goatcounter.com/count`. HTTPS script URL used. Archived/previews and the legacy Let's Talk alias were not modified.
- Build 003c behavior and storage unchanged. Counts begin after deployment; verify real hits in the GoatCounter dashboard. Daily reporting to Milo's dashboard remains a separate integration; keep API tokens server-side and publish only aggregate counts.
