Save the code as `connect.cjs`. Keep the hostname from the panel so the driver can verify the TLS certificate. Open a terminal in the same folder and install the Node.js driver.

```bash
npm install mysql2
```

In Bash or Zsh, run this line, paste your database password when the terminal waits and press Enter. The password stays hidden.

```bash
IFS= read -rs FILESS_DB_PASSWORD && export FILESS_DB_PASSWORD
```

In PowerShell 7.1 or later, use this command instead.

```powershell
$env:FILESS_DB_PASSWORD = Read-Host -MaskInput 'MySQL password'
```

Run the check in the same terminal.

```bash
node connect.cjs
```

For a database named `my_project`, expect `Connected to my_project`. The script reads the database name and closes the connection. Close the terminal to clear the password.

If you see `ER_ACCESS_DENIED_ERROR`, check the database user and password. For `ETIMEDOUT`, check the hostname, assigned port and network access.
