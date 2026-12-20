package config

import (
 "fmt"
 "go-todo-desktop/models"
 "gorm.io/driver/sqlite"
 "gorm.io/gorm"
)

var DB *gorm.DB

func ConnectDB() {
 var err error
 DB, err = gorm.Open(sqlite.Open("todo_app.db"), &gorm.Config{})
 if err != nil {
  panic("Gagal terkoneksi ke database SQLite!")
 }

 fmt.Println("Koneksi Database SQLite Berhasil!")

 // Auto Migration Model
 DB.AutoMigrate(&models.Task{})
}
