"""Run both panel templates against local driver doubles, without network access."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"hostname": "db.test", "port": "4321", "user": "demo", "database": "my_project"}

NODE_DRIVER = """
const assert = require("node:assert/strict");
exports.createConnection = async ({host, port, user, database, password, ssl}) => {
  assert.deepEqual(ssl, {rejectUnauthorized: true, verifyIdentity: true});
  assert.deepEqual([host, port, user, database, password],
    ["db.test", 4321, "demo", "my_project", process.env.FILESS_DB_PASSWORD]);
  const error = Object.assign(new Error(password), {code: "TEST_ERROR"});
  if (process.env.FAIL === "connect") throw error;
  return {
    async query(sql) {
      assert.equal(sql, "SELECT DATABASE() AS db");
      if (process.env.FAIL === "query") throw error;
      return [[{db: "current_database"}]];
    },
    async end() { console.log("connection closed"); }
  };
};
"""

PYTHON_DRIVER = """
import os
from contextlib import contextmanager
from unittest.mock import Mock

class Error(Exception):
    errno = "TEST_ERROR"

@contextmanager
def connect(host, port, user, database, password, **kwargs):
    assert kwargs["ssl_verify_cert"] and kwargs["ssl_verify_identity"]
    assert (host, port, user, database, password) == (
        "db.test", 4321, "demo", "my_project", os.environ["FILESS_DB_PASSWORD"])
    if os.environ["FAIL"] == "connect":
        raise Error(password)
    @contextmanager
    def cursor():
        result = Mock()
        result.fetchone.return_value = ("current_database",)
        if os.environ["FAIL"] == "query":
            result.execute.side_effect = Error(password)
        try:
            yield result
        finally:
            result.execute.assert_called_once_with("SELECT DATABASE()")
            print("cursor closed")
    try:
        yield Mock(cursor=cursor)
    finally:
        print("connection closed")
"""


class MySQLExamples(unittest.TestCase):
    def test_examples(self):
        for language, extension, runtime, driver, stub in [
            ("nodejs", "js", "node", "node_modules/mysql2/promise.js", NODE_DRIVER),
            ("python", "py", sys.executable, "mysql/connector.py", PYTHON_DRIVER),
        ]:
            with tempfile.TemporaryDirectory() as temp:
                path = Path(temp)
                (path / driver).parent.mkdir(parents=True)
                (path / driver).write_text(stub)
                if language == "python":
                    (path / "mysql/__init__.py").touch()
                code = (ROOT / language / f"MySQL.{extension}").read_text()
                for key, value in FIELDS.items():
                    code = code.replace(f"<${key}>", value)
                self.assertNotIn("<$", code)
                filename = "connect.cjs" if language == "nodejs" else "connect.py"
                (path / filename).write_text(code)
                instructions = (ROOT / language / "MySQL_pkg.md").read_text()
                self.assertIn(filename, instructions)
                self.assertIn("FILESS_DB_PASSWORD", instructions)
                for fail in ("", "missing", "connect", "query"):
                    with self.subTest(language=language, failure=fail):
                        secret = "local-test-only-$&"
                        env = dict(os.environ, FAIL=fail, FILESS_DB_PASSWORD=secret)
                        if fail == "missing":
                            del env["FILESS_DB_PASSWORD"]
                        run = subprocess.run([runtime, filename], cwd=path, env=env,
                                             capture_output=True, text=True, timeout=5)
                        self.assertNotIn(secret, run.stdout + run.stderr)
                        self.assertEqual(run.returncode, int(bool(fail)), run.stderr)
                        lines = [] if fail else ["Connected to current_database"]
                        if fail in ("", "query"):
                            if language == "python":
                                lines.append("cursor closed")
                            lines.append("connection closed")
                        self.assertEqual(run.stdout.splitlines(), lines)
                        if fail:
                            self.assertIn("FILESS_DB_PASSWORD" if fail == "missing" else "TEST_ERROR", run.stderr)
                            self.assertNotIn("Traceback", run.stderr)


if __name__ == "__main__":
    unittest.main()
