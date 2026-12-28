# filess.io connection examples
A repository of code examples to connect to multiple database engines.

## Contributing

The following placeholders are replaced

```
host => <$hostname>
port => <$port>
username => <$user>
password => <$password>
database => <$database>
```

The [Node.js](nodejs/MySQL_pkg.md) and [Python](python/MySQL_pkg.md) MySQL examples read the password from `FILESS_DB_PASSWORD`. They require a trusted TLS certificate for the database hostname.

Run `python3 tests/test_mysql.py` with Python 3 and Node.js installed to check both examples offline.
