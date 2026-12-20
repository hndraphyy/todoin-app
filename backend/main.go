package main

import (
 "go-todo-desktop/config"
 "go-todo-desktop/routes"

 "github.com/gofiber/fiber/v2"
 "github.com/gofiber/fiber/v2/middleware/cors"
 "github.com/gofiber/fiber/v2/middleware/logger"
)

func main() {
 app := fiber.New()

 // Logger Middleware
 app.Use(logger.New())

 // CORS Middleware (Membuat Desktop App Frontend seperti Electron/Tauri/Wails/Web bisa akses API)
 app.Use(cors.New(cors.Config{
  AllowOrigins: "*",
  AllowHeaders: "Origin, Content-Type, Accept, Authorization",
  AllowMethods: "GET, POST, PUT, DELETE",
 }))

 // Koneksi DB
 config.ConnectDB()

 // Register Routes
 routes.SetupRoutes(app)

 // Jalankan di Port 8080
 app.Listen(":8080")
}
