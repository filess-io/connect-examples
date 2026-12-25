const { createClient } = require("redis");

const client = createClient({
  username: "<$user>",
  password: "<$password>",
  // Connections are always encrypted
  socket: { host: "<$hostname>", port: Number("<$port>"), tls: true },
});
client.on("error", console.error);

async function main() {
  await client.connect();

  await client.set("greeting", "Hello world!", { EX: 60 });
  console.log(await client.get("greeting")); // Hello world!
  await client.close();
}

main().catch(console.error);
