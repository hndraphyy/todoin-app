package handlers

import (
	"go-todo-desktop/config"
	"go-todo-desktop/models"
	"time"

	"github.com/gofiber/fiber/v2"
)

type MonthlyChartData struct {
	Month     string `json:"month"`
	Total     int64  `json:"total"`
	Completed int64  `json:"completed"`
}

type DashboardResponse struct {
	TotalTask      int64              `json:"total_task"`
	CompletedTask  int64              `json:"completed_task"`
	CompletionRate float64            `json:"completion_rate"`
	CurrentStreak  int                `json:"current_streak"`
	TodayTasks     []models.Task      `json:"today_tasks"`
	YearlyChart    []MonthlyChartData `json:"yearly_chart"`
}

func GetDashboardStats(c *fiber.Ctx) error {
	var totalTask int64
	var completedTask int64

	// 1. Total & Completed Task
	config.DB.Model(&models.Task{}).Count(&totalTask)
	config.DB.Model(&models.Task{}).Where("status = ?", "completed").Count(&completedTask)

	// 2. Completion Rate
	var completionRate float64 = 0
	if totalTask > 0 {
		completionRate = (float64(completedTask) / float64(totalTask)) * 100
	}

	// 3. List 5 Task Deadline Hari Ini
	var todayTasks []models.Task
	now := time.Now()
	startOfDay := time.Date(now.Year(), now.Month(), now.Day(), 0, 0, 0, 0, now.Location())
	endOfDay := time.Date(now.Year(), now.Month(), now.Day(), 23, 59, 59, 999999999, now.Location())

	config.DB.Where("deadline_at BETWEEN ? AND ?", startOfDay, endOfDay).
		Limit(5).
		Order("deadline_at ASC").
		Find(&todayTasks)

	// 4. Current Streak Calculation
	currentStreak := calculateStreak()

	// 5. Chart 1 Tahun Terakhir (12 Bulan)
	yearlyChart := getYearlyChartData()

	return c.JSON(DashboardResponse{
		TotalTask:      totalTask,
		CompletedTask:  completedTask,
		CompletionRate: completionRate,
		CurrentStreak:  currentStreak,
		TodayTasks:     todayTasks,
		YearlyChart:    yearlyChart,
	})
}

// Hitung berapa hari berturut-turut user menyelesaikan task hingga hari ini
func calculateStreak() int {
	// PERBAIKAN: Ubah tipe data menjadi []string karena DATE() di SQLite menghasilkan string
	var dates []string
	config.DB.Model(&models.Task{}).
		Select("DISTINCT DATE(completed_at) as date").
		Where("status = ? AND completed_at IS NOT NULL", "completed").
		Order("date DESC").
		Find(&dates)

	if len(dates) == 0 {
		return 0
	}

	streak := 0
	today := time.Now()

	// PERBAIKAN: Format tanggal hari ini ke string "YYYY-MM-DD"
	checkDate := today.Format("2006-01-02")

	// Cek apakah ada task selesai hari ini atau kemarin untuk menjaga streak
	if !containsDate(dates, checkDate) {
		checkDate = today.AddDate(0, 0, -1).Format("2006-01-02")
	}

	for containsDate(dates, checkDate) {
		streak++
		// PERBAIKAN: Parse kembali ke time.Time untuk mengurangi 1 hari, lalu format lagi ke string
		parsedDate, _ := time.Parse("2006-01-02", checkDate)
		checkDate = parsedDate.AddDate(0, 0, -1).Format("2006-01-02")
	}

	return streak
}

// PERBAIKAN: Ubah parameter dates menjadi []string dan target menjadi string
func containsDate(dates []string, target string) bool {
	for _, d := range dates {
		if d == target {
			return true
		}
	}
	return false
}

func getYearlyChartData() []MonthlyChartData {
	var chart []MonthlyChartData
	now := time.Now()

	for i := 11; i >= 0; i-- {
		monthDate := now.AddDate(0, -i, 0)
		startOfMonth := time.Date(monthDate.Year(), monthDate.Month(), 1, 0, 0, 0, 0, monthDate.Location())
		endOfMonth := startOfMonth.AddDate(0, 1, -1).Add(23*time.Hour + 59*time.Minute + 59*time.Second)

		var monthTotal int64
		var monthCompleted int64

		config.DB.Model(&models.Task{}).
			Where("created_at BETWEEN ? AND ?", startOfMonth, endOfMonth).
			Count(&monthTotal)

		config.DB.Model(&models.Task{}).
			Where("status = ? AND completed_at BETWEEN ? AND ?", "completed", startOfMonth, endOfMonth).
			Count(&monthCompleted)

		chart = append(chart, MonthlyChartData{
			Month:     startOfMonth.Format("Jan 2006"),
			Total:     monthTotal,
			Completed: monthCompleted,
		})
	}
	return chart
}