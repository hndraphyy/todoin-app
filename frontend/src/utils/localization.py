TRANSLATIONS = {
    "en": {
        "sidebar": {"dashboard": "Dashboard", "tasks": "Tasks List", "exit": "Exit App", "lang": "Language"},
        "filter": {"search": "Search by task...", "priority": "All Priorities", "date": "mm/dd/yyyy"},
        "task_view": {"title": "Tasks List", "add_btn": "Add Task"},
        "task_list": {"active": "Task Active", "completed": "Task Completed", "pending": "Task Pending", "overdue": "Task Overdue"},
        "task_item": {
            "deadline": "Deadline:", "no_deadline": "No Deadline", 
            "hold": "Hold Task", "detail": "Detail", "edit": "Edit", "delete": "Delete",
            "hold": "Hold/Pending", "mark_active": "Mark as Active",
        },
        "form": {
            "title_add": "Add New Task", "title_edit": "Edit Task",
            "input_title": "Task Title *", "input_desc": "Description (Optional)",
            "input_prio": "Priority *", "prio_high": "High", "prio_med": "Medium", "prio_low": "Low",
            "btn_date": "Select Date *", "btn_time": "Select Time *",
            "btn_cancel": "Cancel", "btn_save": "Save",
            "err_title": "Title is required!", "err_prio": "Priority is required!",
            "err_date": "Date is required!", "err_time": "Time is required!"
        },
        "detail": {
            "title": "Task Details", "lbl_title": "Title", "lbl_desc": "Description",
            "lbl_prio": "Priority", "lbl_status": "Status", "lbl_deadline": "Deadline", "btn_close": "Close"
        },
        "delete": {"ask": "Are you sure you want to delete", "btn_cancel": "Cancel", "btn_delete": "Delete"},
        "home": {"title": "Dashboard", "desc": "Charts and Statistics will be displayed here."},
        "dashboard": {
            "title": "Dashboard", "desc": "Your productivity summary this year.",
            "streak": "Current Streak", "days": "Days",
            "completion": "Completion Rate", "total": "Total Tasks",
            "today_tasks": "Tasks Due Today"
        },
    },
    "id": {
        "sidebar": {"dashboard": "Dasbor", "tasks": "Daftar Tugas", "exit": "Keluar Aplikasi", "lang": "Bahasa"},
        "filter": {"search": "Cari tugas...", "priority": "Semua Prioritas", "date": "hh/bb/tttt"},
        "task_view": {"title": "Daftar Tugas", "add_btn": "Tambah Tugas"},
        "task_list": {"active": "Aktif", "completed": "Selesai", "pending": "Tertunda", "overdue": "Terlewat"},
        "task_item": {
            "deadline": "Tenggat:", "no_deadline": "Tanpa Tenggat", 
            "hold": "Tunda Tugas", "detail": "Detail", "edit": "Ubah", "delete": "Hapus",
            "hold": "Tunda", "mark_active": "Tandai Aktif",
        },
        "form": {
            "title_add": "Tambah Tugas Baru", "title_edit": "Ubah Tugas",
            "input_title": "Judul Tugas *", "input_desc": "Deskripsi (Opsional)",
            "input_prio": "Prioritas *", "prio_high": "Tinggi", "prio_med": "Sedang", "prio_low": "Rendah",
            "btn_date": "Pilih Tanggal *", "btn_time": "Pilih Jam *",
            "btn_cancel": "Batal", "btn_save": "Simpan",
            "err_title": "Judul wajib diisi!", "err_prio": "Prioritas wajib diisi!",
            "err_date": "Tanggal wajib diisi!", "err_time": "Jam wajib diisi!"
        },
        "detail": {
            "title": "Detail Tugas", "lbl_title": "Judul", "lbl_desc": "Deskripsi",
            "lbl_prio": "Prioritas", "lbl_status": "Status", "lbl_deadline": "Tenggat", "btn_close": "Tutup"
        },
        "delete": {"ask": "Yakin ingin menghapus", "btn_cancel": "Batal", "btn_delete": "Hapus"},
        "home": {"title": "Dasbor", "desc": "Grafik dan Statistik akan ditampilkan di sini."},
        "dashboard": {
            "title": "Dasbor", "desc": "Ringkasan produktivitasmu tahun ini.",
            "streak": "Rentetan Hari", "days": "Hari",
            "completion": "Tingkat Selesai", "total": "Total Tugas",
            "today_tasks": "Tugas Hari Ini"
        },
    }
}

class L10n:
    _current_lang = "en"

    @classmethod
    def set_lang(cls, lang_code: str):
        cls._current_lang = lang_code

    @classmethod
    def get(cls, category: str, key: str) -> str:
        return TRANSLATIONS.get(cls._current_lang, {}).get(category, {}).get(key, f"Missing:{key}")