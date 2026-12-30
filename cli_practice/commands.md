# My command line cheat sheet (Day 17)

Commands I used in PowerShell, with a real example from my terminal.

| Command | What it does | Example |
|---------|--------------|---------|
| `pwd` | Show the folder I am in | `pwd` |
| `cd` | Go into a folder | `cd cli_practice` |
| `cd ..` | Go up one folder | `cd ..` |
| `mkdir` | Create a folder | `mkdir data\scripts` |
| `New-Item` | Create an empty file | `New-Item data\scripts\hello.py` |
| `Set-Content` | Write text to a file (replaces everything) | `Set-Content data\sales.txt "INV001,ABC,1200"` |
| `Add-Content` | Add a line at the end of a file | `Add-Content data\sales.txt "INV002,XYZ,450"` |
| `cat` | Show what is inside a file | `cat data\sales.txt` |
| `cp` | Copy a file | `cp data\sales.txt data\salesold.txt` |
| `mv` | Move or rename a file | `mv data\salesold.txt data\sales_old.txt` |
| `python` | Run a Python file | `python data\scripts\hello.py` |
| `python -c` | Run one line of Python | `python -c "import os; print(os.getenv('APP_MODE'))"` |
| `$env:NAME = "..."` | Set an environment variable (this terminal only) | `$env:APP_MODE = "test"` |
| `python -m venv` | Create a virtual environment | `python -m venv .venv` |
| `.venv\Scripts\Activate.ps1` | Turn the venv on | `.venv\Scripts\Activate.ps1` |

## Things I learned the hard way

- **Run `cd` first.** My first `mkdir data` and `New-Item sales.txt` ran in the wrong folder, because I had not done `cd cli_practice` yet. Always check with `pwd`.
- **Quotes inside quotes:** `Set-Content hello.py "print("hello")"` breaks. Use different quotes inside: `"print('hello')"`.
- **`mv` to a folder that does not exist fails.** `mv data\salesold.txt old\...` failed because there was no `old` folder.
- **A typo becomes a command:** `ca` and `w` are not the commands I meant. Use **Tab** to auto-complete and the **Up arrow** to fix the last command.
- **A file name is not a command:** typing `commands.md` does not create the file. Use `New-Item commands.md`.

---

# More commands to learn (read later)

## Moving around and looking

| Command | What it does | Example |
|---------|--------------|---------|
| `ls` | List files | `ls` |
| `ls -Force` | List files, including hidden ones like `.env` and `.venv` | `ls -Force` |
| `cd ~` | Go to my home folder | `cd ~` |
| `cd -` | Go back to the previous folder (PowerShell 7 only, not Windows PowerShell 5.1) | `cd -` |
| `tree /f` | Show a folder and everything inside as a tree | `tree /f cli_practice` |
| `cls` | Clear the screen | `cls` |

## Files and folders

| Command | What it does | Example |
|---------|--------------|---------|
| `rm` | Delete a file (**no Recycle Bin**) | `rm data\sales_old.txt` |
| `rm -r` | Delete a folder and everything in it (**no Recycle Bin**) | `rm -r old_folder` |
| `cp -r` | Copy a whole folder | `cp -r data data_backup` |
| `Get-Content -Tail 5` | Show only the last 5 lines (good for big log files) | `Get-Content app.log -Tail 5` |
| `Get-Content -Wait` | Keep showing new lines as they are added (live log) | `Get-Content app.log -Wait` |
| `code .` | Open the current folder in VS Code | `code .` |
| `explorer .` | Open the current folder in File Explorer | `explorer .` |

## Searching

| Command | What it does | Example |
|---------|--------------|---------|
| `Get-ChildItem -Recurse -Filter` | Find files by name in all subfolders | `Get-ChildItem -Recurse -Filter *.py` |
| `Select-String` | Find text inside files | `Select-String -Path *.py -Pattern "import requests"` |
| `Get-ChildItem -Recurse \| Select-String` | Find text in all subfolders | `Get-ChildItem -Recurse -Filter *.py \| Select-String "requests"` |

## Environment variables

| Command | What it does | Example |
|---------|--------------|---------|
| `$env:NAME` | Show one variable | `$env:APP_MODE` |
| `Get-ChildItem env:` | Show all variables | `Get-ChildItem env:` |
| `$env:PATH` | The list of folders Windows searches for programs | `$env:PATH` |
| `Remove-Item env:NAME` | Delete a variable | `Remove-Item env:APP_MODE` |

## Programs and processes

| Command | What it does | Example |
|---------|--------------|---------|
| `Get-Command` | Find where a program is installed | `Get-Command python` |
| `Get-Process` | List running programs | `Get-Process python` |
| `Stop-Process` | Stop a program by its id | `Stop-Process -Id 1234` |
| `Get-History` | Show the commands I typed in this terminal | `Get-History` |

## Keyboard shortcuts

| Key | What it does |
|-----|--------------|
| **Tab** | Auto-complete a file or folder name |
| **Up / Down arrow** | Bring back earlier commands |
| **Ctrl + C** | Stop a running program |
| **Ctrl + R** | Search my old commands (type part of one) |
| **Ctrl + L** | Clear the screen |

## Daily commands from earlier days

| Area | Command | What it does |
|------|---------|--------------|
| Python | `python file.py` | Run a file |
| Python | `python -m venv .venv` | Create a venv |
| Python | `pip install requests` | Install a library (venv active!) |
| Python | `pip freeze \| Set-Content -Encoding ascii requirements.txt` | Save the library list (not `>`, it writes UTF-16) |
| Python | `pip install -r requirements.txt` | Install everything from the list |
| Python | `pytest` | Run the tests |
| Git | `git status` | What changed? |
| Git | `git add .` + `git commit -m "..."` | Save a commit |
| Git | `git log --oneline` | Show the history |
| Git | `git push` | Upload to GitHub |

## Windows (PowerShell) vs Linux

Most servers and the cloud run Linux, so learn both names.

| PowerShell | Linux | What it does |
|-----------|-------|--------------|
| `pwd`, `cd`, `ls`, `mkdir`, `cat`, `cp`, `mv`, `rm` | same | Same commands on both |
| `New-Item file.txt` | `touch file.txt` | Create an empty file |
| `Set-Content f.txt "hi"` | `echo "hi" > f.txt` | Write to a file |
| `Add-Content f.txt "hi"` | `echo "hi" >> f.txt` | Add a line |
| `Select-String "text" *.py` | `grep "text" *.py` | Find text in files |
| `$env:APP_MODE = "test"` | `export APP_MODE=test` | Set an environment variable |
| `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` | Turn on a venv |
| `C:\Users\me\fde` | `/home/me/fde` | Paths use `\` on Windows and `/` on Linux |
| `cls` | `clear` | Clear the screen |
| (case does not matter) | **case matters**: `Data` and `data` are different | File names |

## Safety rules

1. Run `pwd` before every `rm`. Deleting in the wrong folder is the most common terminal accident.
2. `rm -r` (and `rm -rf` on Linux) deletes without asking and without a Recycle Bin.
3. Never paste a command from the internet that you don't understand, especially one with `rm`, `curl ... | sh`, or `Invoke-Expression`.
4. Never type a password or key directly in a command. It stays in your history file. Use `.env` or environment variables instead.
