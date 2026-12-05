package routes

import (
 "go-todo-desktop/handlers"

 "github.com/gofiber/fiber/v2"
)

func SetupRoutes(app *fiber.App) {
 api := app.Group("/api")

 // Dashboard Endpoint
 api.Get("/dashboard", handlers.GetDashboardStats)

 // Task Management Endpoints
 api.Get("/tasks", handlers.GetTasks)
 api.Get("/tasks/:id", handlers.GetTaskByID)
 api.Post("/tasks", handlers.CreateTask)
 api.Put("/tasks/:id", handlers.UpdateTask)
 api.Delete("/tasks/:id", handlers.DeleteTask)
}
