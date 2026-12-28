Save the code as `connect.py`. Keep the hostname from the panel so the driver can verify the TLS certificate. Open a terminal in the same folder and install the Python driver in a virtual environment.

**Bash or Zsh**

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install mysql-connector-python
```

Run this line, paste your database password when the terminal waits and press Enter. The password stays hidden.

```bash
IFS= read -rs FILESS_DB_PASSWORD && export FILESS_DB_PASSWORD
```

Run the check in the same terminal.

```bash
python3 connect.py
```

**PowerShell 7.1 or later**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install mysql-connector-python
```

Enter the database password at the prompt.

```powershell
$env:FILESS_DB_PASSWORD = Read-Host -MaskInput 'MySQL password'
```

Run the check in the same terminal.

```powershell
.\.venv\Scripts\python.exe connect.py
```

For a database named `my_project`, expect `Connected to my_project`. The script reads the database name and closes the connection. Close the terminal to clear the password.

If you see `1045`, check the database user and password. For `2003`, check the hostname, assigned port and network access.
