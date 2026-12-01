# SteveOS Build 002 — editable filesystem

## Try it without installing anything
1. Extract the ZIP to a folder (keep all files together).
2. Open `index.html` in Chrome or Edge.
3. Click **Load content folder** and select the included `content` folder.
4. Try `ls`, `cd technology-history`, `ls`, `cat linux/early-linux.txt`, `cd ~`, `man steve` and `ls -la`.
5. Edit/add/delete ordinary UTF-8 `.txt` files in `content` with Notepad, VS Code, nano or vi. Click **Reload files** and select the folder again after changes.

## Automatic local listing (optional, requires Python 3)
In the extracted folder run `python refresh_index.py --serve` (or `python3` on Linux). Open http://localhost:8000/. Each `ls` refreshes the index by scanning the content directory. `cat` reads the actual file again, so edits are visible without changing JavaScript. Stop the server with Ctrl+C.

## Hosting on GitHub Pages (not deployed yet)
Keep `index.html` and `content/` together in the desired site subdirectory. Static web hosting cannot enumerate directories on demand, so the included `content/index.json` lists the paths. Run `python refresh_index.py` after adding, renaming or deleting files, then commit the changed index and content. Editing an existing file does not require rebuilding the index. In a future build, run this script in the existing GitHub Pages deployment workflow before publishing so new files are indexed automatically. Ensure the deployment includes dot-prefixed files/directories if you want the hidden Easter eggs (Jekyll may exclude them). Do not replace the existing site homepage.

## Content editing rules
- Everything in `content/` is meant to be public. Never place passwords, private data or actual secrets there. Dot-prefixed names are not access controls.
- Only `.txt` files are indexed. Subdirectories show up when they contain text files. Empty directories are not listed.
- `content/man/steve.txt` controls `man steve`.
- No visitor can modify your source files through this simulated terminal. No real Bash or sudo commands are executed.
- The terminal theme remains #FFCC00. Editor simulations and package manager come later.

## Validation
JavaScript syntax check and command logic tests with a mocked DOM and real text files passed, including new/edited/deleted files, directory navigation, and hidden entries. The browser in the test environment blocked navigation, so real-browser interaction and mobile testing remain to be done.

## Repository installation
This copy lives in `steveos/` in the personal portfolio repository. Expected site URL: https://steven.gerbitz.org/steveos/. Existing homepage and deployment settings are unchanged. New or removed files require regenerating `content/index.json` and committing it; existing text file edits do not. Hidden files may be excluded by the existing Pages/Jekyll build.

## Build 003 — installable editors
- No optional editor installed by default. apt/apt-get is part of the base shell. `sudo apt update`, `sudo apt install vi`, `sudo apt install nano`, `apt search`, `apt list --installed`, `sudo apt remove`, `sudo apt upgrade` supported. vim aliases vi.
- Package manifests and payloads live in packages/. Installation fetches payloads, copies their command descriptors and man pages into persistent browser-local virtual /usr/bin and /usr/share/man, and registers commands. `ls /usr/bin`, `which vi`, `cat /var/lib/dpkg/status` show state. This is not Debian apt or a native executable.
- Editors read public portfolio files without changing them. New .txt scratch files under /home/guest can be edited and saved locally in the browser. No real disk writes, server execution or GitHub writes from visitors. Browser storage availability determines persistence.
- CRT #ffcc00 and portfolio content preserved. Hosted indexing automation remains separate and unfinished. Actual browser verification outstanding.
