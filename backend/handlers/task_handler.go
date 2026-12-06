package handlers

import (
 "go-todo-desktop/config"
 "go-todo-desktop/models"
 "time"

 "github.com/gofiber/fiber/v2"
)

// GET /api/tasks (Dengan Filter & Search)
func GetTasks(c *fiber.Ctx) error {
 var tasks []models.Task
 query := config.DB.Model(&models.Task{})

 // Auto-update status overdue untuk task yang lewat deadline
 now := time.Now()
 config.DB.Model(&models.Task{}).
  Where("status != ? AND status != ? AND deadline_at < ?", "completed", "overdue", now).
  Update("status", "overdue")

 // Filter Search (Judul / Deskripsi)
 if search := c.Query("search"); search != "" {
  query = query.Where("title LIKE ? OR description LIKE ?", "%"+search+"%", "%"+search+"%")
 }

 // Filter Status (active, completed, overdue, pending)
 if status := c.Query("status"); status != "" {
  query = query.Where("status = ?", status)
 }

 // Filter Priority (low, medium, high)
 if priority := c.Query("priority"); priority != "" {
  query = query.Where("priority = ?", priority)
 }

 // Filter Tanggal (YYYY-MM-DD)
 if dateStr := c.Query("date"); dateStr != "" {
  parsedDate, err := time.Parse("2006-01-02", dateStr)
  if err == nil {
   start := time.Date(parsedDate.Year(), parsedDate.Month(), parsedDate.Day(), 0, 0, 0, 0, parsedDate.Location())
   end := start.Add(24 * time.Hour)
   query = query.Where("deadline_at BETWEEN ? AND ?", start, end)
  }
 }

 query.Order("deadline_at ASC").Find(&tasks)
 return c.JSON(tasks)
}

// GET /api/tasks/:id
func GetTaskByID(c *fiber.Ctx) error {
 id := c.Params("id")
 var task models.Task
 if err := config.DB.First(&task, id).Error; err != nil {
  return c.Status(404).JSON(fiber.Map{"error": "Task tidak ditemukan"})
 }
 return c.JSON(task)
}

// Struct Request Tambah / Edit Task
type TaskInput struct {
 Title       string `json:"title"`
 Description string `json:"description"`
 DeadlineAt  string `json:"deadline_at"` // Format ISO8601: "2026-11-30T14:30:00Z" atau "2026-11-30 14:30"
 Priority    string `json:"priority"`    // low, medium, high
 Status      string `json:"status"`      // active, completed, overdue, pending
}

// POST /api/tasks (Tambah Task)
func CreateTask(c *fiber.Ctx) error {
 var input TaskInput
 if err := c.BodyParser(&input); err != nil {
  return c.Status(400).JSON(fiber.Map{"error": "Invalid request body"})
 }

 deadline, err := time.Parse(time.RFC3339, input.DeadlineAt)
 if err != nil {
  // Fallback parse jika format tanpa zona waktu
  deadline, _ = time.Parse("2006-01-02 15:04", input.DeadlineAt)
 }

 status := input.Status
 if status == "" {
  status = "active"
 }
 if status != "completed" && time.Now().After(deadline) && !deadline.IsZero() {
  status = "overdue"
 }

 task := models.Task{
  Title:       input.Title,
  Description: input.Description,
  DeadlineAt:  deadline,
  Priority:    input.Priority,
  Status:      status,
 }

 config.DB.Create(&task)
 return c.Status(201).JSON(task)
}

// PUT /api/tasks/:id (Edit Task)
func UpdateTask(c *fiber.Ctx) error {
 id := c.Params("id")
 var task models.Task

 if err := config.DB.First(&task, id).Error; err != nil {
  return c.Status(404).JSON(fiber.Map{"error": "Task tidak ditemukan"})
 }

 var input TaskInput
 if err := c.BodyParser(&input); err != nil {
  return c.Status(400).JSON(fiber.Map{"error": "Invalid request body"})
 }

 if input.Title != "" {
  task.Title = input.Title
 }
 if input.Description != "" {
  task.Description = input.Description
 }
 if input.Priority != "" {
  task.Priority = input.Priority
 }
 if input.DeadlineAt != "" {
  deadline, err := time.Parse(time.RFC3339, input.DeadlineAt)
  if err != nil {
   deadline, _ = time.Parse("2006-01-02 15:04", input.DeadlineAt)
  }
  task.DeadlineAt = deadline
 }

 // Update Status & Waktu Penyelesaian
 if input.Status != "" {
  task.Status = input.Status
  if input.Status == "completed" && task.CompletedAt == nil {
   now := time.Now()
   task.CompletedAt = &now
  } else if input.Status != "completed" {
   task.CompletedAt = nil
  }
 }

 config.DB.Save(&task)
 return c.JSON(task)
}

// DELETE /api/tasks/:id (Hapus Task)
func DeleteTask(c *fiber.Ctx) error {
 id := c.Params("id")
 var task models.Task

 if err := config.DB.First(&task, id).Error; err != nil {
  return c.Status(404).JSON(fiber.Map{"error": "Task tidak ditemukan"})
 }

 // TAMBAHKAN .Unscoped() DI SINI
 config.DB.Unscoped().Delete(&task) 
 return c.JSON(fiber.Map{"message": "Task berhasil dihapus"})
}