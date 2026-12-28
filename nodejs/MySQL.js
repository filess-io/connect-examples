const mysql = require("mysql2/promise");

async function main() {
  const password = process.env.FILESS_DB_PASSWORD;
  if (!password) {
    console.error("Set FILESS_DB_PASSWORD before running this example.");
    process.exitCode = 1;
    return;
  }

  const connection = await mysql.createConnection({
    host: "<$hostname>",
    port: Number("<$port>"),
    user: "<$user>",
    database: "<$database>",
    password,
    ssl: { rejectUnauthorized: true, verifyIdentity: true },
    connectTimeout: 10000,
  });

  try {
    const [rows] = await connection.query("SELECT DATABASE() AS db");
    console.log("Connected to", rows[0].db);
  } finally {
    await connection.end();
  }
}

main().catch((error) => {
  console.error("MySQL check failed (%s). Check the connection details.", error.code ?? "unknown");
  process.exitCode = 1;
});
