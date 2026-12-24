package main

import (
	"context"
	"crypto/tls"
	"fmt"
	"time"

	"github.com/redis/go-redis/v9"
)

func main() {
	ctx := context.Background()

	client := redis.NewClient(&redis.Options{
		Addr:     "<$hostname>:<$port>",
		Username: "<$user>",
		Password: "<$password>",
		// Connections are always encrypted
		TLSConfig: &tls.Config{MinVersion: tls.VersionTLS12},
	})
	defer client.Close()

	err := client.Set(ctx, "greeting", "Hello world!", time.Minute).Err()
	CheckError(err)

	greeting, err := client.Get(ctx, "greeting").Result()
	CheckError(err)

	fmt.Println(greeting) // Hello world!
}

func CheckError(err error) {
	if err != nil {
		panic(err)
	}
}
