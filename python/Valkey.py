import valkey

# Connections are always encrypted
client = valkey.Valkey(
    host="<$hostname>",
    port=int("<$port>"),
    username="<$user>",
    password="<$password>",
    ssl=True,
    decode_responses=True,
)

client.set("greeting", "Hello world!", ex=60)
print(client.get("greeting"))  # Hello world!

client.close()
