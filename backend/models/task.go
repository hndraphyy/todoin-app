package models

import (
 "time"

 "gorm.io/gorm"
)

type Task struct {
 ID          uint           `gorm:"primaryKey" json:"id"`
 Title       string         `gorm:"type:varchar(255);not null" json:"title"`
 Description string         `gorm:"type:text" json:"description"`
 DeadlineAt  time.Time      `json:"deadline_at"`  // Menyimpan tanggal dan jam deadline
 Priority    string         `gorm:"type:varchar(20);default:'medium'" json:"priority"` // low, medium, high
 Status      string         `gorm:"type:varchar(20);default:'active'" json:"status"`   // active, completed, overdue, pending
 CompletedAt *time.Time     `json:"completed_at"` // Catatan waktu saat task selesai (untuk kalkulasi streak)
 CreatedAt   time.Time      `json:"created_at"`
 UpdatedAt   time.Time      `json:"updated_at"`
 DeletedAt   gorm.DeletedAt `gorm:"index" json:"-"`
}
