package main

import (
	"database/sql"
	"fmt"
	"net"
	"os"
	"path/filepath"
	"sync"
	"time"

	"github.com/gopxl/beep/v2"
	"github.com/gopxl/beep/v2/mp3"
	"github.com/gopxl/beep/v2/speaker"
	_ "github.com/mattn/go-sqlite3"
)

var instanceLock net.Listener

func acquireLock() bool {
	listener, err := net.Listen("tcp", "127.0.0.1:54632")
	if err != nil {
		return false
	}
	instanceLock = listener
	return true
}

func getAppDataDir() string {
	home, _ := os.UserHomeDir()
	dir := filepath.Join(home, ".todoin-app")
	os.MkdirAll(dir, 0755)
	return dir
}

func findFile(relPaths []string) string {
	wd, _ := os.Getwd()
	for _, p := range relPaths {
		fullPath := filepath.Join(wd, p)
		if _, err := os.Stat(fullPath); err == nil {
			return fullPath
		}
	}
	exe, _ := os.Executable()
	execDir := filepath.Dir(exe)
	for _, p := range relPaths {
		fullPath := filepath.Join(execDir, p)
		if _, err := os.Stat(fullPath); err == nil {
			return fullPath
		}
	}
	return ""
}

var speakerOnce sync.Once
var speakerReady bool

func playSound(soundPath string) {
	if soundPath == "" {
		return
	}

	f, err := os.Open(soundPath)
	if err != nil {
		return
	}
	defer f.Close()

	streamer, format, err := mp3.Decode(f)
	if err != nil {
		return
	}
	defer streamer.Close()

	speakerOnce.Do(func() {
		if err := speaker.Init(format.SampleRate, format.SampleRate.N(time.Second/10)); err == nil {
			speakerReady = true
		}
	})

	if !speakerReady {
		return
	}

	speaker.Clear()

	done := make(chan bool)
	speaker.Play(beep.Seq(streamer, beep.Callback(func() {
		done <- true
	})))

	<-done
}

func sendNotification(title, message string) {
	appDataDir := getAppDataDir()
	notifFile := filepath.Join(appDataDir, "notif.txt")
	tempFile := notifFile + ".tmp"

	content := fmt.Sprintf("%s|%s", title, message)
	if err := os.WriteFile(tempFile, []byte(content), 0644); err == nil {
		os.Rename(tempFile, notifFile)
	}
}

func main() {
	if !acquireLock() {
		return
	}

	appDataDir := getAppDataDir()

	soundPaths := []string{
		filepath.Join("assets", "sounds", "alarm.mp3"),
		filepath.Join("sounds", "alarm.mp3"),
		filepath.Join("data", "flutter_assets", "sounds", "alarm.mp3"),
		filepath.Join("..", "frontend", "assets", "sounds", "alarm.mp3"),
		filepath.Join("..", "Frameworks", "App.framework", "Resources", "flutter_assets", "sounds", "alarm.mp3"),
	}
	soundPath := findFile(soundPaths)

	notified1h := make(map[int]bool)
	notifiedDue := make(map[int]bool)

	for {
		dbPath := filepath.Join(appDataDir, "todo_app.db")
		if _, err := os.Stat(dbPath); os.IsNotExist(err) {
			dbPath = findFile([]string{"todo_app.db", filepath.Join("..", "backend", "todo_app.db")})
		}

		if dbPath == "" {
			time.Sleep(10 * time.Second)
			continue
		}

		dsn := fmt.Sprintf("file:%s?cache=shared&_busy_timeout=5000", dbPath)
		db, err := sql.Open("sqlite3", dsn)
		if err == nil {
			rows, err := db.Query("SELECT id, title, deadline_at FROM tasks WHERE status != 'completed' AND deadline_at IS NOT NULL AND deadline_at != '0001-01-01T00:00:00Z'")
			if err == nil {
				now := time.Now().UTC()
				for rows.Next() {
					var id int
					var title, deadlineStr string
					rows.Scan(&id, &title, &deadlineStr)

					deadline, err := time.Parse(time.RFC3339, deadlineStr)
					if err != nil {
						deadline, err = time.Parse("2006-01-02T15:04:05", deadlineStr)
						if err != nil {
							continue
						}
					}

					diffSeconds := deadline.Sub(now).Seconds()
					localTime := deadline.Local().Format("15:04")

					// ALARM 1: Kurang 1 Jam
					if diffSeconds >= 3300 && diffSeconds <= 3600 && !notified1h[id] {
						notified1h[id] = true
						msg := fmt.Sprintf("Tugas '%s' akan jatuh tempo pukul %s.", title, localTime)
						go sendNotification("⏳ Pengingat Deadline", msg)
						go playSound(soundPath)
					}

					// ALARM 2: Tepat Waktu
					if diffSeconds >= -60 && diffSeconds <= 30 && !notifiedDue[id] {
						notifiedDue[id] = true
						msg := fmt.Sprintf("Tugas '%s' sudah melewati batas waktu.", title)
						go sendNotification("Waktu Deadline Tiba!", msg)
						go playSound(soundPath)
					}
				}
				rows.Close()
			}
			db.Close()
		}
		time.Sleep(30 * time.Second)
	}
}
