package main

import (
	"database/sql"
	"fmt"
	"net"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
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
	for _, p := range relPaths {
		if filepath.IsAbs(p) {
			if _, err := os.Stat(p); err == nil {
				return p
			}
		}
	}
	wd, _ := os.Getwd()
	for _, p := range relPaths {
		if !filepath.IsAbs(p) {
			fullPath := filepath.Join(wd, p)
			if _, err := os.Stat(fullPath); err == nil {
				return fullPath
			}
		}
	}
	exe, _ := os.Executable()
	execDir := filepath.Dir(exe)
	for _, p := range relPaths {
		if !filepath.IsAbs(p) {
			fullPath := filepath.Join(execDir, p)
			if _, err := os.Stat(fullPath); err == nil {
				return fullPath
			}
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

func sendNativeNotification(title, message, iconPath string) {
	switch runtime.GOOS {
	case "linux":
		args := []string{"-u", "critical", "-a", "Todoin App"}
		if iconPath != "" {
			args = append(args, "-i", iconPath)
		}
		args = append(args, title, message)
		exec.Command("notify-send", args...).Run()

	case "darwin":
		script := fmt.Sprintf(`display notification "%s" with title "%s"`, message, title)
		exec.Command("osascript", "-e", script).Run()

	case "windows":
		ps := fmt.Sprintf(`
		[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null
		$t = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
		$n = $t.GetElementsByTagName("text")
		$n.Item(0).AppendChild($t.CreateTextNode("%s")) | Out-Null
		$n.Item(1).AppendChild($t.CreateTextNode("%s")) | Out-Null
		[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("Todoin App").Show([Windows.UI.Notifications.ToastNotification]::new($t))
		`, title, message)
		exec.Command("powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps).Run()
	}
}

func main() {
	if !acquireLock() {
		return
	}

	appDataDir := getAppDataDir()

	soundPath := findFile([]string{
		filepath.Join("sounds", "alarm.mp3"),
		filepath.Join("assets", "sounds", "alarm.mp3"),
		filepath.Join("..", "frontend", "assets", "sounds", "alarm.mp3"),
		"/opt/todoin-app/app/assets/sounds/alarm.mp3",
	})

	iconPath := findFile([]string{
		"icon.png",
		filepath.Join("assets", "icon.png"),
		filepath.Join("..", "frontend", "assets", "icon.png"),
		"/usr/share/icons/hicolor/256x256/apps/todoin-app.png",
		"/opt/todoin-app/app/assets/icon.png",
	})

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

					if diffSeconds >= 3300 && diffSeconds <= 3600 && !notified1h[id] {
						notified1h[id] = true
						msg := fmt.Sprintf("Tugas '%s' akan jatuh tempo pukul %s.", title, localTime)
						go sendNativeNotification("⏳ Pengingat Deadline", msg, iconPath)
						go playSound(soundPath)
					}

					if diffSeconds >= -60 && diffSeconds <= 30 && !notifiedDue[id] {
						notifiedDue[id] = true
						msg := fmt.Sprintf("Tugas '%s' sudah melewati batas waktu.", title)
						go sendNativeNotification("🚨 Waktu Deadline Tiba!", msg, iconPath)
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
