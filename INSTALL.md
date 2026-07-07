# Install on Frappe Cloud

1. Push this repository to GitHub as a public repo.
2. Frappe Cloud > Bench > Apps > Add App.
3. Select repository and branch `main`.
4. Deploy the bench.
5. Site > Apps > Install App > `monday_boards`.

# Required GitHub structure

The repository root must contain:

```text
README.md
setup.py
pyproject.toml
MANIFEST.in
monday_boards/
```

Inside `monday_boards/` there must be:

```text
hooks.py
patches.txt
modules.txt
monday_boards/doctype/...
```

# Windows push commands

```cmd
cd %USERPROFILE%\Downloads\monday_boards_workos_pro

git init
git add .
git commit -m "Complete Monday Boards WorkOS"
git branch -M main
git remote set-url origin https://github.com/meusmantariq/monday_boards.git
git push -u origin main
```

If remote does not exist:

```cmd
git remote add origin https://github.com/meusmantariq/monday_boards.git
git push -u origin main
```
