import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import random
import os
import sys
from PIL import Image, ImageTk

# Создание локальных папок для ресурсов кастомизации
os.makedirs("wallpapers", exist_ok=True)
os.makedirs("icons", exist_ok=True)

class CustomDialog(tk.Toplevel):
    def __init__(self, parent, title, prompt, initial_value=""):
        super().__init__(parent)
        self.title(title)
        self.result = None
        self.parent = parent
        
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        
        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() // 2) - 150
        y = parent.winfo_rooty() + (parent.winfo_height() // 2) - 60
        
        self.geometry(f"300x130+{x}+{y}")
        
        content_frame = tk.Frame(self, bg='#ffffff')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(content_frame, text=prompt, bg='#ffffff', fg='#2c3e50', font=("Segoe UI", 10)).pack(pady=5)
        
        self.entry = tk.Entry(content_frame, font=("Segoe UI", 11), bg='#f8f9fa', bd=1, relief=tk.SOLID)
        self.entry.pack(pady=5, fill=tk.X)
        self.entry.insert(0, initial_value)
        self.entry.select_range(0, tk.END)
        self.entry.focus()
        
        btn_frame = tk.Frame(content_frame, bg='#ffffff')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="OK", command=self.ok, bg='#2ecc71', fg='white', 
                  font=("Segoe UI", 9), relief=tk.FLAT, width=8).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=self.cancel, bg='#e74c3c', fg='white', 
                  font=("Segoe UI", 9), relief=tk.FLAT, width=8).pack(side=tk.LEFT, padx=5)
        
        self.entry.bind("<Return>", lambda e: self.ok())
        self.entry.bind("<Escape>", lambda e: self.cancel())
        
        self.lift()
        self.wait_window()
    
    def ok(self):
        self.result = self.entry.get()
        self.destroy()
    
    def cancel(self):
        self.result = None
        self.destroy()


class CustomDialogWithContent(tk.Toplevel):
    def __init__(self, parent, title, prompt1, prompt2):
        super().__init__(parent)
        self.title(title)
        self.result_name = None
        self.result_content = None
        self.parent = parent
        
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        
        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() // 2) - 150
        y = parent.winfo_rooty() + (parent.winfo_height() // 2) - 80
            
        self.geometry(f"300x180+{x}+{y}")
        
        content_frame = tk.Frame(self, bg='#ffffff')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tk.Label(content_frame, text=prompt1, bg='#ffffff', fg='#2c3e50', font=("Segoe UI", 9)).pack(pady=5)
        self.name_entry = tk.Entry(content_frame, font=("Segoe UI", 10), bg='#f8f9fa', bd=1, relief=tk.SOLID)
        self.name_entry.pack(pady=3, fill=tk.X)
        
        tk.Label(content_frame, text=prompt2, bg='#ffffff', fg='#2c3e50', font=("Segoe UI", 9)).pack(pady=5)
        self.content_entry = tk.Entry(content_frame, font=("Segoe UI", 10), bg='#f8f9fa', bd=1, relief=tk.SOLID)
        self.content_entry.pack(pady=3, fill=tk.X)
        
        btn_frame = tk.Frame(content_frame, bg='#ffffff')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="OK", command=self.ok, bg='#2ecc71', fg='white', 
                  font=("Segoe UI", 9), relief=tk.FLAT, width=8).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Cancel", command=self.cancel, bg='#e74c3c', fg='white', 
                  font=("Segoe UI", 9), relief=tk.FLAT, width=8).pack(side=tk.LEFT, padx=5)
        
        self.name_entry.focus()
        self.name_entry.bind("<Return>", lambda e: self.content_entry.focus())
        self.content_entry.bind("<Return>", lambda e: self.ok())
        
        self.lift()
        self.wait_window()
    
    def ok(self):
        self.result_name = self.name_entry.get()
        self.result_content = self.content_entry.get()
        self.destroy()
    
    def cancel(self):
        self.result_name = None
        self.result_content = None
        self.destroy()


class SimpleMessageDialog(tk.Toplevel):
    def __init__(self, parent, title, message, is_error=False):
        super().__init__(parent)
        self.title(title)
        self.parent = parent
        
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        
        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() // 2) - 125
        y = parent.winfo_rooty() + (parent.winfo_height() // 2) - 50
            
        self.geometry(f"250x100+{x}+{y}")
        
        content_frame = tk.Frame(self, bg='#ffffff')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        color = '#e74c3c' if is_error else '#2ecc71'
        tk.Label(content_frame, text=message, bg='#ffffff', fg=color, font=("Segoe UI", 10)).pack(pady=15)
        tk.Button(content_frame, text="OK", command=self.destroy, bg='#3498db', fg='white', 
                  font=("Segoe UI", 9), relief=tk.FLAT, width=8).pack()
        
        self.lift()
        self.wait_window()


class ShutdownDialog(tk.Toplevel):
    """Диалог подтверждения выключения системы"""
    def __init__(self, parent, os_instance, on_shutdown):
        super().__init__(parent)
        self.os = os_instance
        self.on_shutdown = on_shutdown
        self.title("Завершение работы")
        
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        
        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() // 2) - 200
        y = parent.winfo_rooty() + (parent.winfo_height() // 2) - 120
        
        self.geometry(f"400x250+{x}+{y}")
        
        # Основное содержимое
        content_frame = tk.Frame(self, bg='#ffffff')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=20)
        
        # Иконка и заголовок
        top_frame = tk.Frame(content_frame, bg='#ffffff')
        top_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(top_frame, text="⏻", bg='#ffffff', fg='#e74c3c', font=("Segoe UI", 32)).pack(side=tk.LEFT, padx=(0, 15))
        tk.Label(top_frame, text="Завершение работы", bg='#ffffff', fg='#2c3e50', 
                 font=("Segoe UI", 14, "bold")).pack(side=tk.LEFT)
        
        # Считаем активные процессы
        active_processes = [p for p in self.os.processes if p["status"] == "Запущен" and p["name"] != "Диспетчер задач"]
        active_count = len(active_processes)
        
        if active_count > 0:
            tk.Label(content_frame, text=f"Есть активные процессы ({active_count} шт.)", 
                     bg='#ffffff', fg='#e74c3c', font=("Segoe UI", 11)).pack(pady=5)
            tk.Label(content_frame, text="Все несохранённые данные будут потеряны.", 
                     bg='#ffffff', fg='#7f8c8d', font=("Segoe UI", 10)).pack(pady=2)
        else:
            tk.Label(content_frame, text="Нет активных процессов", 
                     bg='#ffffff', fg='#2ecc71', font=("Segoe UI", 11)).pack(pady=5)
        
        tk.Label(content_frame, text="Вы действительно хотите выключить систему?", 
                 bg='#ffffff', fg='#2c3e50', font=("Segoe UI", 11)).pack(pady=(15, 20))
        
        # Кнопки (увеличенного размера)
        btn_frame = tk.Frame(content_frame, bg='#ffffff')
        btn_frame.pack(pady=10)
        
        shutdown_btn = tk.Button(btn_frame, text="Выключить", command=self.do_shutdown, 
                                  bg='#e74c3c', fg='white', font=("Segoe UI", 11, "bold"), 
                                  relief=tk.FLAT, width=15, padx=10, pady=5)
        shutdown_btn.pack(side=tk.LEFT, padx=15)
        
        cancel_btn = tk.Button(btn_frame, text="Отмена", command=self.cancel, 
                                bg='#3498db', fg='white', font=("Segoe UI", 11), 
                                relief=tk.FLAT, width=15, padx=10, pady=5)
        cancel_btn.pack(side=tk.LEFT, padx=15)
        
        # Привязываем Escape к отмене
        self.bind("<Escape>", lambda e: self.cancel())
        
        self.lift()
    
    def do_shutdown(self):
        self.destroy()
        self.on_shutdown()
    
    def cancel(self):
        self.destroy()


class VirtualFileSystem:
    def __init__(self, os_instance=None):
        self.os = os_instance
        self.root = "C:"
        self.current_dir = self.root
        self.files = {
            "C:": {"type": "dir", "children": ["system.log"]},
            "C:system.log": {"type": "file", "content": "# MiniOS System Log\n# Created: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n\n"}
        }
    
    def log_action(self, text):
        if self.os:
            self.os.add_log(f"[VFS] {text}")
    
    def _normalize_path(self, path):
        if not path:
            return self.root
        path = path.replace("\\\\", "\\")
        return path
    
    def _join_path(self, parent, name):
        if parent == "C:":
            return parent + name
        return parent + "\\" + name
    
    def list_dir(self, path=None):
        if path is None:
            path = self.current_dir
        path = self._normalize_path(path)
        
        if path in self.files and self.files[path]["type"] == "dir":
            return self.files[path]["children"].copy()
        return []
    
    def get_file_content(self, path):
        path = self._normalize_path(path)
        if path in self.files and self.files[path]["type"] == "file":
            self.log_action(f"Чтение файла: {path}")
            return self.files[path]["content"]
        return None
    
    def save_file(self, path, content):
        path = self._normalize_path(path)
        if path in self.files and self.files[path]["type"] == "file":
            self.files[path]["content"] = content
            self.log_action(f"Изменен файл: {path}")
            return True
        return False
    
    def append_to_file(self, path, content):
        path = self._normalize_path(path)
        if path in self.files and self.files[path]["type"] == "file":
            self.files[path]["content"] += content
            return True
        return False
    
    def create_file(self, path, name, content=""):
        parent_path = self._normalize_path(path)
        full_path = self._join_path(parent_path, name)
        
        if full_path not in self.files:
            self.files[full_path] = {"type": "file", "content": content}
            if parent_path in self.files:
                if name not in self.files[parent_path]["children"]:
                    self.files[parent_path]["children"].append(name)
            self.log_action(f"Создан файл: {full_path}")
            return True
        return False

    def create_dir(self, path, name):
        parent_path = self._normalize_path(path)
        full_path = self._join_path(parent_path, name)
        
        if full_path not in self.files:
            self.files[full_path] = {"type": "dir", "children": []}
            if parent_path in self.files:
                if name not in self.files[parent_path]["children"]:
                    self.files[parent_path]["children"].append(name)
            self.log_action(f"Создана папка: {full_path}")
            return True
        return False
    
    def delete_item(self, path, name):
        parent_path = self._normalize_path(path)
        full_path = self._join_path(parent_path, name)
        
        if full_path in self.files:
            if self.files[full_path]["type"] == "dir":
                to_delete = [k for k in self.files.keys() if k.startswith(full_path + "\\") or k == full_path]
                for k in to_delete:
                    self.files.pop(k, None)
            else:
                self.files.pop(full_path, None)
            
            if parent_path in self.files and name in self.files[parent_path]["children"]:
                self.files[parent_path]["children"].remove(name)
            self.log_action(f"Удален объект: {full_path}")
            return True
        return False
    
    def cd(self, target):
        if target == "..":
            if self.current_dir != self.root:
                if "\\" in self.current_dir:
                    parts = self.current_dir.split("\\")
                    self.current_dir = "\\".join(parts[:-1])
                else:
                    self.current_dir = self.root
            self.log_action(f"Переход вверх: {self.current_dir}")
            return True
        
        new_path = self._join_path(self.current_dir, target)
        new_path = self._normalize_path(new_path)
        
        if new_path in self.files and self.files[new_path]["type"] == "dir":
            self.current_dir = new_path
            self.log_action(f"Переход в папку: {self.current_dir}")
            return True
        return False


class InternalWindow(tk.Frame):
    def __init__(self, os_instance, title, width, height, app_content_func, process_id=None):
        super().__init__(os_instance.desktop, bg='#ffffff', highlightbackground='#cfd8dc', highlightthickness=1)
        self.os = os_instance
        self.title = title
        self.process_id = process_id
        self.is_minimized = False
        self.is_suspended = False
        
        dw = max(os_instance.desktop.winfo_width(), 1100)
        dh = max(os_instance.desktop.winfo_height(), 600)
        x = max(180, (dw - width) // 2 + len(os_instance.running_apps) * 20)
        y = max(60, (dh - height) // 2 + len(os_instance.running_apps) * 20)
        self.saved_geometry = (x, y, width, height)
        self.place(x=x, y=y, width=width, height=height)
        
        self.title_bar = tk.Frame(self, bg='#f5f7f8', height=32)
        self.title_bar.pack(fill=tk.X, side=tk.TOP)
        self.title_bar.pack_propagate(False)
        
        self.lbl_title = tk.Label(self.title_bar, text=self.title, bg='#f5f7f8', fg='#2c3e50', font=("Segoe UI", 9, "bold"))
        self.lbl_title.pack(side=tk.LEFT, padx=10)
        
        self.close_btn = tk.Button(self.title_bar, text="✕", command=self.close, bg='#f5f7f8', fg='#7f8c8d',
                   activebackground='#e74c3c', activeforeground='white', relief=tk.FLAT, width=4)
        self.close_btn.pack(side=tk.RIGHT, fill=tk.Y)

        self.min_btn = tk.Button(self.title_bar, text="─", command=self.minimize, bg='#f5f7f8', fg='#7f8c8d',
                  activebackground='#cfd8dc', relief=tk.FLAT, width=4)
        self.min_btn.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.title_bar.bind("<Button-1>", self.start_drag)
        self.title_bar.bind("<B1-Motion>", self.drag)
        self.lbl_title.bind("<Button-1>", self.start_drag)
        self.lbl_title.bind("<B1-Motion>", self.drag)
        
        self.content_frame = tk.Frame(self, bg='#ffffff')
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        self.app_controller = app_content_func(self.content_frame)
        
        self.taskbar_button = self.os.add_to_taskbar(title, self)
        self.os.running_apps.append(self)
        self.focus_window()

    def start_drag(self, event):
        if self.is_suspended: return
        self._drag_x = event.x
        self._drag_y = event.y
        self.focus_window()

    def drag(self, event):
        if self.is_suspended: return
        x = self.winfo_x() + event.x - self._drag_x
        y = self.winfo_y() + event.y - self._drag_y
        self.place(x=x, y=y)
        self.saved_geometry = (x, y, self.winfo_width(), self.winfo_height())

    def focus_window(self, event=None):
        if self.is_minimized:
            self.restore()
        self.lift()

    def minimize(self):
        self.is_minimized = True
        self.place_forget()
        self.os.add_log(f"Окно '{self.title}' свернуто")

    def restore(self):
        self.is_minimized = False
        x, y, w, h = self.saved_geometry
        self.place(x=x, y=y, width=w, height=h)
        self.lift()
        self.os.add_log(f"Окно '{self.title}' восстановлено")

    def toggle_minimize(self):
        if self.is_minimized:
            self.restore()
        else:
            self.minimize()

    def set_suspended_state(self, state: bool):
        self.is_suspended = state
        if state:
            self.block_widgets(self.content_frame)
            self.lbl_title.config(fg='#7f8c8d', text=f"{self.title} (Приостановлен)")
        else:
            self.unblock_widgets(self.content_frame)
            self.lbl_title.config(fg='#2c3e50', text=self.title)

    def block_widgets(self, parent):
        for child in parent.winfo_children():
            try:
                child.configure(state='disabled')
            except:
                pass
            self.block_widgets(child)

    def unblock_widgets(self, parent):
        for child in parent.winfo_children():
            try:
                child.configure(state='normal')
            except:
                pass
            self.unblock_widgets(child)

    def close(self):
        if self.taskbar_button:
            self.taskbar_button.destroy()
        if self in self.os.running_apps:
            self.os.running_apps.remove(self)
        if self.process_id:
            self.os.remove_process(self.process_id)
        self.os.add_log(f"Приложение '{self.title}' закрыто")
        self.destroy()


class FileManagerUI:
    def __init__(self, parent_frame, os_instance):
        self.os = os_instance
        self.path_var = tk.StringVar(value=self.os.vfs.current_dir)
        
        nav = tk.Frame(parent_frame, bg='#ffffff')
        nav.pack(fill=tk.X, pady=4)
        
        tk.Button(nav, text="⬆ Назад", command=self.go_back, bg='#eceff1', relief=tk.FLAT).pack(side=tk.LEFT, padx=5)
        
        self.path_entry = tk.Entry(nav, textvariable=self.path_var, state='readonly', 
                                    bg='#f1f3f4', fg='#2c3e50', bd=1, relief=tk.SOLID)
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipady=2)
        
        actions_panel = tk.Frame(parent_frame, bg='#f5f7f8')
        actions_panel.pack(fill=tk.X, padx=6, pady=5)
        
        tk.Button(actions_panel, text="Создать папку", command=self.create_folder, 
                  bg='#e3f2fd', relief=tk.FLAT, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
        tk.Button(actions_panel, text="Создать файл", command=self.create_file_dialog, 
                  bg='#e8f5e9', relief=tk.FLAT, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)
        tk.Button(actions_panel, text="Удалить", command=self.delete_selected, 
                 bg='#ffebee', fg='#c62828', relief=tk.FLAT, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=2)

        list_frame = tk.Frame(parent_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.lbox = tk.Listbox(list_frame, bg='#ffffff', fg='#2c3e50', font=("Consolas", 11), 
                              selectbackground='#3498db', yscrollcommand=scrollbar.set)
        self.lbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.lbox.yview)
        
        self.lbox.bind("<Double-Button-1>", self.on_double_click)
        self.refresh_view()

    def refresh_view(self):
        self.lbox.delete(0, tk.END)
        items = self.os.vfs.list_dir()
        for item in sorted(items):
            current = self.os.vfs.current_dir
            if current == "C:":
                full_path = current + item
            else:
                full_path = current + "\\" + item
            
            if full_path in self.os.vfs.files and self.os.vfs.files[full_path].get("type") == "dir":
                self.lbox.insert(tk.END, f"📁 {item}")
            else:
                self.lbox.insert(tk.END, f"📄 {item}")
        
        self.path_var.set(self.os.vfs.current_dir)

    def go_back(self):
        self.os.vfs.cd("..")
        self.refresh_view()

    def create_folder(self):
        dialog = CustomDialog(self.lbox, "Новая папка", "Введите название папки:")
        if dialog.result and dialog.result.strip():
            name = dialog.result.strip()
            if self.os.vfs.create_dir(self.os.vfs.current_dir, name):
                self.refresh_view()
                self.os.add_log(f"Создана папка: {name}")
            else:
                SimpleMessageDialog(self.lbox, "Ошибка", "Папка с таким именем уже существует!", is_error=True)

    def create_file_dialog(self):
        dialog = CustomDialogWithContent(self.lbox, "Новый файл", 
                                          "Введите имя файла (например: note.txt):", 
                                          "Введите текст внутри файла (необязательно):")
        if dialog.result_name and dialog.result_name.strip():
            name = dialog.result_name.strip()
            content = dialog.result_content or ""
            if self.os.vfs.create_file(self.os.vfs.current_dir, name, content):
                self.refresh_view()
                self.os.add_log(f"Создан файл: {name}")
            else:
                SimpleMessageDialog(self.lbox, "Ошибка", "Файл с таким именем уже существует!", is_error=True)

    def delete_selected(self):
        if not self.lbox.curselection():
            SimpleMessageDialog(self.lbox, "Внимание", "Выберите элемент для удаления!", is_error=False)
            return
        
        raw = self.lbox.get(self.lbox.curselection())
        name = raw[2:]
        
        result = messagebox.askyesno("Подтверждение удаления", f"Удалить '{name}'?\nЭто действие необратимо!", parent=self.lbox)
        
        if result:
            if self.os.vfs.delete_item(self.os.vfs.current_dir, name):
                self.refresh_view()
                self.os.add_log(f"Удален объект: {name}")
            else:
                SimpleMessageDialog(self.lbox, "Ошибка", "Не удалось удалить объект!", is_error=True)

    def on_double_click(self, event):
        if not self.lbox.curselection(): 
            return
        raw = self.lbox.get(self.lbox.curselection())
        name = raw[2:]
        
        current = self.os.vfs.current_dir
        if current == "C:":
            full_path = current + name
        else:
            full_path = current + "\\" + name
        
        if full_path in self.os.vfs.files:
            file_info = self.os.vfs.files[full_path]
            if file_info.get("type") == "dir":
                if self.os.vfs.cd(name):
                    self.refresh_view()
            else:
                data = self.os.vfs.get_file_content(full_path)
                if data is not None:
                    self.os.open_notepad(file_path=full_path, initial_content=data)


class NotepadUI:
    def __init__(self, parent_frame, os_instance, file_path=None, initial_content=""):
        self.os = os_instance
        self.current_file_path = file_path
        
        menubar = tk.Frame(parent_frame, bg='#f5f7f8', bd=1, relief=tk.SOLID)
        menubar.pack(side=tk.TOP, fill=tk.X)
        
        tk.Button(menubar, text="Новый", command=self.new_file, bg='#f5f7f8', relief=tk.FLAT, padx=10).pack(side=tk.LEFT)
        tk.Button(menubar, text="Сохранить", command=self.handle_save, bg='#f5f7f8', relief=tk.FLAT, padx=10).pack(side=tk.LEFT)
        
        text_frame = tk.Frame(parent_frame)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_area = tk.Text(text_frame, bg='#ffffff', fg='#000000', font=("Consolas", 11), 
                                  insertbackground='black', wrap=tk.WORD, yscrollcommand=scrollbar.set)
        self.text_area.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_area.yview)
        
        if initial_content:
            self.text_area.insert(1.0, initial_content)

    def new_file(self):
        if self.text_area.get(1.0, tk.END).strip():
            result = messagebox.askyesno("Блокнот", "Сохранить изменения перед созданием нового файла?", parent=self.text_area)
            if result:
                self.handle_save()
        self.text_area.delete(1.0, tk.END)
        self.current_file_path = None

    def handle_save(self):
        if self.current_file_path:
            content_data = self.text_area.get(1.0, tk.END)
            if self.os.vfs.save_file(self.current_file_path, content_data):
                SimpleMessageDialog(self.text_area, "MiniOS", "Изменения сохранены!", is_error=False)
                self.os.add_log(f"Сохранен файл: {self.current_file_path}")
                self.notify_file_manager()
        else:
            curr_dir = self.os.vfs.current_dir
            dialog = CustomDialog(self.text_area, "Сохранить как", 
                                   f"Введите имя файла:\n(текущая папка: {curr_dir})\nнапример: notes.txt", 
                                   "notes.txt")
            if dialog.result and dialog.result.strip():
                name = dialog.result.strip()
                if not name.endswith(".txt") and "." not in name: 
                    name += ".txt"
                    
                content_data = self.text_area.get(1.0, tk.END)
                
                if curr_dir == "C:":
                    target_path = curr_dir + name
                else:
                    target_path = curr_dir + "\\" + name
                
                if self.os.vfs.create_file(curr_dir, name, content_data):
                    SimpleMessageDialog(self.text_area, "MiniOS", "Файл успешно создан!", is_error=False)
                else:
                    self.os.vfs.save_file(target_path, content_data)
                    SimpleMessageDialog(self.text_area, "MiniOS", "Файл успешно перезаписан!", is_error=False)
                    
                self.current_file_path = target_path
                self.os.add_log(f"Сохранен новый файл: {name}")
                self.notify_file_manager()
            
    def notify_file_manager(self):
        for p in self.os.processes:
            if p["name"] == "Файловый менеджер" and p["status"] == "Запущен" and p["app"]:
                if hasattr(p["app"], "app_controller"):
                    p["app"].app_controller.refresh_view()


class CalculatorUI:
    def __init__(self, parent_frame, os_instance):
        self.os = os_instance
        self.expr = ""
        
        self.res_var = tk.StringVar(value="0")
        display = tk.Entry(parent_frame, textvariable=self.res_var, font=("Consolas", 16), 
                           bg='#f8f9fa', fg='#2c3e50', bd=1, relief=tk.SOLID, justify=tk.RIGHT)
        display.pack(fill=tk.X, padx=5, pady=5, ipady=4)
        
        grid = tk.Frame(parent_frame, bg='#ffffff')
        grid.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        btns = [['7','8','9','/'], ['4','5','6','*'], ['1','2','3','-'], ['C','0','=','+']]
        
        for r_idx, row in enumerate(btns):
            for c_idx, char in enumerate(row):
                b = tk.Button(grid, text=char, font=("Segoe UI", 12), bg='#eceff1', fg='#2c3e50', 
                             relief=tk.RAISED, command=lambda k=char: self.press(k))
                b.grid(row=r_idx, column=c_idx, sticky="nsew", padx=3, pady=3)
            grid.grid_rowconfigure(r_idx, weight=1)
        for c_idx in range(4): 
            grid.grid_columnconfigure(c_idx, weight=1)
    
    def press(self, key):
        if key == '=':
            try:
                self.expr = str(eval(self.expr))
                self.res_var.set(self.expr)
            except:
                self.res_var.set("Ошибка")
                self.expr = ""
        elif key == 'C':
            self.expr = ""
            self.res_var.set("0")
        else:
            if self.res_var.get() == "0" and key not in "+-*/":
                self.expr = key
            else:
                self.expr += key
            self.res_var.set(self.expr)


class MiniOS:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("OS")
        self.root.geometry("1200x720")
        self.root.configure(bg='#eceff1')
        
        self.vfs = VirtualFileSystem(self)
        self.running_apps = []
        self.process_counter = 1
        
        # Массив/структура процессов
        self.processes = []
        
        self.wallpaper_image = None
        self.wallpaper_label = None
        self.loaded_icons = {}
        
        # Переменная для CPU в панели задач
        self.cpu_label_taskbar = None
        
        self.init_styles()
        self.show_login_screen()
        self.root.mainloop()
    
    def get_next_process_id(self):
        pid = self.process_counter
        self.process_counter += 1
        return pid
    
    def add_process(self, name, app_instance):
        """Добавление процесса в массив"""
        pid = self.get_next_process_id()
        process = {
            "id": pid,
            "name": name,
            "status": "Запущен",
            "app": app_instance
        }
        self.processes.append(process)
        app_instance.process_id = pid
        self.add_log(f"Запущен процесс: {name} (PID: {pid})")
        self.update_task_manager()
        return pid
    
    def remove_process(self, pid):
        """Удаление процесса из массива"""
        for i, p in enumerate(self.processes):
            if p["id"] == pid:
                self.add_log(f"Остановлен процесс: {p['name']} (PID: {pid})")
                self.processes.pop(i)
                break
        self.update_task_manager()
    
    def update_process_status(self, pid, status):
        """Обновление статуса процесса в массиве"""
        for p in self.processes:
            if p["id"] == pid:
                p["status"] = status
                break
        self.update_task_manager()

    def update_task_manager(self):
        """Обновление окна диспетчера задач"""
        for app in self.running_apps:
            if app.title == "Диспетчер задач" and hasattr(app, "app_controller"):
                if hasattr(app.app_controller, "refresh_table"):
                    app.app_controller.refresh_table()

    def init_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", bg="#ffffff", fg="#2c3e50", fieldbg="#ffffff", font=("Segoe UI", 9))
        style.configure("Treeview.Heading", bg="#eceff1", fg="#2c3e50", font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[('selected', '#3498db')], foreground=[('selected', '#ffffff')])

    def show_login_screen(self):
        self.login_frame = tk.Frame(self.root, bg="#2c3e50")
        self.login_frame.pack(fill=tk.BOTH, expand=True)
        
        center_frame = tk.Frame(self.login_frame, bg="#34495e", padx=20, pady=20, bd=2, relief=tk.RIDGE)
        center_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        tk.Label(center_frame, text="OS", fg="#ffffff", bg="#34495e", font=("Segoe UI", 16, "bold")).pack(pady=10)
        
        tk.Label(center_frame, text="Пользователь:", fg="#ecf0f1", bg="#34495e", font=("Segoe UI", 10)).pack(anchor=tk.W)
        self.user_entry = tk.Entry(center_frame, font=("Segoe UI", 11), width=25)
        self.user_entry.pack(pady=5)
        self.user_entry.insert(0, "admin")
        
        tk.Label(center_frame, text="Пароль:", fg="#ecf0f1", bg="#34495e", font=("Segoe UI", 10)).pack(anchor=tk.W)
        self.pass_entry = tk.Entry(center_frame, font=("Segoe UI", 11), width=25, show="*")
        self.pass_entry.pack(pady=5)
        self.pass_entry.insert(0, "admin")
        
        tk.Button(center_frame, text="Войти", command=self.authenticate, bg="#2ecc71", fg="white", 
                  font=("Segoe UI", 11, "bold"), relief=tk.FLAT, width=15).pack(pady=15)
        
    def authenticate(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()
        
        if username == "admin" and password == "admin":
            self.login_frame.destroy()
            self.create_desktop_layout()
            self.root.after(100, self.auto_load_wallpaper)
            self.update_tray_time()
            self.start_cpu_monitor()  # Запускаем мониторинг CPU
            self.add_log("[SYS] MiniOS успешно загружена. Вход выполнен.")
        else:
            SimpleMessageDialog(self.login_frame, "Ошибка входа", "Неверное имя пользователя или пароль!", is_error=True)

    def create_desktop_layout(self):
        # ЗАМЕНЕНО: Frame на Canvas для поддержки прозрачности иконок
        self.desktop = tk.Canvas(self.root, bg='#cfd8dc', highlightthickness=0)
        self.desktop.pack(fill=tk.BOTH, expand=True)

        self.taskbar = tk.Frame(self.root, bg='#ffffff', height=45, bd=1, relief=tk.SOLID)
        self.taskbar.pack(fill=tk.X, side=tk.BOTTOM)
        self.taskbar.pack_propagate(False)
        
        self.start_btn = tk.Button(self.taskbar, text="Пуск", font=("Segoe UI", 10, "bold"),
                                   bg='#34495e', fg='white', activebackground='#2c3e50',
                                   relief=tk.FLAT, padx=15, command=self.show_start_menu)
        self.start_btn.pack(side=tk.LEFT, fill=tk.Y, padx=4, pady=4)
        
        self.apps_panel = tk.Frame(self.taskbar, bg='#ffffff')
        self.apps_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.tray = tk.Frame(self.taskbar, bg='#ffffff', padx=10)
        self.tray.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Индикатор CPU в панели задач
        self.cpu_label_taskbar = tk.Label(self.tray, text="CPU: 0%", font=("Segoe UI", 9, "bold"), 
                                          bg='#ffffff', fg='#2e7d32', width=10)
        self.cpu_label_taskbar.pack(side=tk.RIGHT, padx=10)
        
        self.time_label = tk.Label(self.tray, text="", font=("Segoe UI", 9), bg='#ffffff', fg='#2c3e50')
        self.time_label.pack(side=tk.RIGHT)
        
        self.date_label = tk.Label(self.tray, text="", font=("Segoe UI", 9), bg='#ffffff', fg='#2c3e50')
        self.date_label.pack(side=tk.RIGHT, padx=5)

    def start_cpu_monitor(self):
        """Запускает эмуляцию загрузки CPU в панели задач"""
        def update_cpu():
            if not self.cpu_label_taskbar or not self.cpu_label_taskbar.winfo_exists():
                return
            # Вычисляем загрузку CPU на основе активных процессов
            active_procs = sum(1 for p in self.processes if p["status"] == "Запущен")
            if active_procs == 0:
                usage = random.randint(0, 5)
            else:
                usage = min(random.randint(10, 30) * active_procs, 100)
            
            self.cpu_label_taskbar.config(text=f"CPU: {usage}%")
            if usage > 75:
                self.cpu_label_taskbar.config(fg='#c62828')
            elif usage > 40:
                self.cpu_label_taskbar.config(fg='#ef6c00')
            else:
                self.cpu_label_taskbar.config(fg='#2e7d32')
            
            self.root.after(1000, update_cpu)
        
        update_cpu()

    def add_log(self, text):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full_line = f"[{stamp}] {text}\n"
        self.vfs.append_to_file("C:system.log", full_line)

    def load_custom_icons(self):
        mapping = {"file_manager.png": "FM", "task_manager.png": "TM", "calculator.png": "CALC", "notepad.png": "NOTE"}
        if os.path.exists("icons"):
            for f, k in mapping.items():
                path = os.path.join("icons", f)
                if os.path.exists(path):
                    try:
                        img = Image.open(path).resize((40, 40), Image.Resampling.LANCZOS)
                        self.loaded_icons[k] = ImageTk.PhotoImage(img)
                    except:
                        self.loaded_icons[k] = None

    def auto_load_wallpaper(self):
        loaded = False
        
        if os.path.exists("wallpapers"):
            valid_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".gif")
            try:
                files = os.listdir("wallpapers")
                image_files = [f for f in files if f.lower().endswith(valid_extensions)]
                
                if image_files:
                    target = os.path.join("wallpapers", image_files[0])
                    try:
                        img = Image.open(target)
                        dw = max(self.desktop.winfo_width(), 1200)
                        dh = max(self.desktop.winfo_height(), 650)
                        img = img.resize((dw, dh), Image.Resampling.LANCZOS)
                        self.wallpaper_image = ImageTk.PhotoImage(img)
                        
                        # ЗАМЕНЕНО: Отрисовка обоев на холсте вместо tk.Label
                        self.desktop.delete("wallpaper")
                        self.desktop.create_image(0, 0, image=self.wallpaper_image, anchor="nw", tags="wallpaper")
                        self.desktop.tag_lower("wallpaper")
                        loaded = True
                        
                        self.add_log(f"[SYS] Загружены обои: {target}")
                    except Exception as e:
                        self.add_log(f"[SYS] Ошибка загрузки обоев: {e}")
            except Exception as e:
                self.add_log(f"[SYS] Ошибка чтения папки wallpapers: {e}")
        
        if not loaded:
            w, h = 1200, 700
            img = Image.new('RGB', (w, h))
            for y in range(h):
                r = int(230 - (y / h) * 20)
                g = int(238 - (y / h) * 15)
                b = int(245 - (y / h) * 10)
                for x in range(w):
                    img.putpixel((x, y), (r, g, b))
            self.wallpaper_image = ImageTk.PhotoImage(img)
            
            # ЗАМЕНЕНО: Отрисовка дефолтных обоев на холсте
            self.desktop.delete("wallpaper")
            self.desktop.create_image(0, 0, image=self.wallpaper_image, anchor="nw", tags="wallpaper")
            self.desktop.tag_lower("wallpaper")
            
            self.add_log("[SYS] Используется стандартный градиентный фон")

        self.load_custom_icons()
        self.render_desktop_icons()

    def render_desktop_icons(self):
        # Очищаем Canvas от старых иконок
        self.desktop.delete("icon")
        
        # На всякий случай удаляем старые виджеты, если они остались
        for w in self.desktop.winfo_children():
            if not isinstance(w, InternalWindow):
                w.destroy()

        icons = [
            ("FM", "Файловый менеджер", "📁", self.open_file_manager, 30, 30),
            ("TM", "Диспетчер задач", "📊", self.open_task_manager, 30, 130),
            ("CALC", "Калькулятор", "🧮", self.open_calculator, 30, 230),
            ("NOTE", "Блокнот", "📝", self.open_notepad, 30, 330)
        ]

        # ЗАМЕНЕНО: Иконки теперь рисуются прямо на Canvas
        for code, label_text, default_fav, cmd, x, y in icons:
            tag = f"icon_{code}"
            
            # Смещаем центр иконки для красивого расположения (x,y раньше были краем Frame)
            cx = x + 50
            cy = y + 30
            
            img_obj = self.loaded_icons.get(code)
            
            # Рисуем саму иконку
            if img_obj:
                self.desktop.create_image(cx, cy, image=img_obj, anchor="center", tags=("icon", tag))
            else:
                self.desktop.create_text(cx, cy, text=default_fav, font=("Segoe UI", 24), tags=("icon", tag))
                
            # Рисуем текст с эффектом тени (черный слой + белый слой сверху), чтобы читалось на любых обоях
            self.desktop.create_text(cx + 1, cy + 36, text=label_text, font=("Segoe UI", 9, "bold"), fill='#000000', tags=("icon", tag))
            self.desktop.create_text(cx, cy + 35, text=label_text, font=("Segoe UI", 9, "bold"), fill='#ffffff', tags=("icon", tag))
            
            # Привязываем одинарный клик ко всей группе элементов иконки
            self.desktop.tag_bind(tag, "<Button-1>", lambda e, c=cmd: c())

    def add_to_taskbar(self, title, window_instance):
        display_title = title[:20] + "..." if len(title) > 20 else title
        btn = tk.Button(self.apps_panel, text=display_title, font=("Segoe UI", 9), bg='#eceff1', fg='#2c3e50', relief=tk.RAISED, padx=8)
        btn.pack(side=tk.LEFT, padx=2, fill=tk.Y, pady=4)
        
        btn.bind("<Button-1>", lambda event: window_instance.toggle_minimize())
        
        def show_context_menu(event):
            menu = tk.Menu(self.root, tearoff=0)
            menu.add_command(label="Развернуть/Свернуть", command=window_instance.toggle_minimize)
            menu.add_command(label="Закрыть", command=window_instance.close)
            x = btn.winfo_rootx()
            y = btn.winfo_rooty() + btn.winfo_height()
            if x + 150 > self.root.winfo_screenwidth():
                x = self.root.winfo_screenwidth() - 160
            menu.post(x, y)
        
        btn.bind("<Button-3>", show_context_menu)
        
        return btn

    def open_file_manager(self):
        self.add_log("[SYS] Запущен Файловый менеджер")
        def create(parent): 
            return FileManagerUI(parent, self)
        app = InternalWindow(self, "Файловый менеджер", 600, 450, create)
        self.add_process("Файловый менеджер", app)

    def open_notepad(self, file_path=None, initial_content=""):
        if file_path:
            title = f"Блокнот - {os.path.basename(file_path)}"
        else:
            title = "Блокнот"
        
        self.add_log(f"[SYS] Запущен {title}")
        
        def create(parent): 
            return NotepadUI(parent, self, file_path, initial_content)
        app = InternalWindow(self, title, 550, 450, create)
        self.add_process(title, app)

    def open_calculator(self):
        title = "Калькулятор"
        self.add_log(f"[SYS] Запущен {title}")
        
        def create(parent): 
            return CalculatorUI(parent, self)
        app = InternalWindow(self, title, 320, 380, create)
        self.add_process(title, app)

    def open_task_manager(self):
        # Проверяем, открыт ли уже диспетчер задач
        for p in self.processes:
            if p["name"] == "Диспетчер задач" and p["status"] == "Запущен":
                p["app"].focus_window()
                return
        
        self.add_log("[SYS] Запущен Диспетчер задач")
        
        class TaskManagerController:
            def __init__(self, parent_frame, os_instance):
                self.os = os_instance
                
                top_panel = tk.Frame(parent_frame, bg='#f5f7f8', bd=1, relief=tk.SOLID)
                top_panel.pack(fill=tk.X, side=tk.TOP, padx=5, pady=5)
                
                self.cpu_label = tk.Label(top_panel, text="📊 Загрузка CPU: 0%", font=("Segoe UI", 11, "bold"), bg='#f5f7f8', fg='#2e7d32')
                self.cpu_label.pack(side=tk.LEFT, padx=10, pady=5)
                
                columns = ("PID", "Процесс", "Статус")
                self.tree = ttk.Treeview(parent_frame, columns=columns, show="headings")
                for col in columns:
                    self.tree.heading(col, text=col)
                    self.tree.column(col, width=130, anchor=tk.CENTER)
                self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
                
                btn_panel = tk.Frame(parent_frame, bg='#ffffff')
                btn_panel.pack(fill=tk.X, side=tk.BOTTOM, pady=5)
                
                tk.Button(btn_panel, text="Остановить", command=self.suspend_proc, bg='#fff3e0', relief=tk.RAISED, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=5)
                tk.Button(btn_panel, text="Запустить", command=self.resume_proc, bg='#e8f5e9', relief=tk.RAISED, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=5)
                tk.Button(btn_panel, text="Завершить", command=self.kill_proc, bg='#ffebee', fg='#c62828', relief=tk.RAISED, font=("Segoe UI", 9, "bold")).pack(side=tk.LEFT, padx=5)
                
                self.refresh_table()
                self.update_cpu_loop()

            def refresh_table(self):
                if not self.tree.winfo_exists(): 
                    return
                selected = None
                if self.tree.selection():
                    selected = self.tree.item(self.tree.selection()[0])['values']
                
                self.tree.delete(*self.tree.get_children())
                for p in self.os.processes:
                    if p["status"] in ["Запущен", "Приостановлен"]:
                        self.tree.insert("", "end", values=(p["id"], p["name"], p["status"]))
                
                if selected:
                    for item in self.tree.get_children():
                        if self.tree.item(item)['values'] == selected:
                            self.tree.selection_set(item)
                            self.tree.see(item)
                            break

            def update_cpu_loop(self):
                if not self.cpu_label.winfo_exists(): 
                    return
                active_procs = sum(1 for p in self.os.processes if p["status"] == "Запущен")
                if active_procs == 0:
                    usage = random.randint(0, 5)
                else:
                    usage = min(random.randint(10, 30) * active_procs, 100)
                
                self.cpu_label.config(text=f"Загрузка CPU: {usage}%")
                if usage > 75:
                    self.cpu_label.config(fg='#c62828')
                elif usage > 40:
                    self.cpu_label.config(fg='#ef6c00')
                else:
                    self.cpu_label.config(fg='#2e7d32')
                self.cpu_label.after(1000, self.update_cpu_loop)

            def suspend_proc(self):
                selected = self.tree.selection()
                if not selected: 
                    return
                val = self.tree.item(selected[0])['values']
                pid = val[0]
                name = val[1]
                
                for p in self.os.processes:
                    if p["id"] == pid and p["status"] == "Запущен" and p["app"]:
                        p["status"] = "Приостановлен"
                        p["app"].set_suspended_state(True)
                        self.os.add_log(f"Процесс '{name}' (PID: {pid}) приостановлен")
                        break
                self.refresh_table()

            def resume_proc(self):
                selected = self.tree.selection()
                if not selected: 
                    return
                val = self.tree.item(selected[0])['values']
                pid = val[0]
                name = val[1]
                
                for p in self.os.processes:
                    if p["id"] == pid and p["status"] == "Приостановлен" and p["app"]:
                        p["status"] = "Запущен"
                        p["app"].set_suspended_state(False)
                        self.os.add_log(f"Процесс '{name}' (PID: {pid}) возобновлен")
                        break
                self.refresh_table()

            def kill_proc(self):
                selected = self.tree.selection()
                if not selected: 
                    return
                val = self.tree.item(selected[0])['values']
                pid = val[0]
                
                for p in self.os.processes:
                    if p["id"] == pid and p["app"]:
                        p["app"].close()
                        break

        def create(parent):
            ctrl = TaskManagerController(parent, self)
            parent.master.app_controller = ctrl
            return ctrl
        
        app = InternalWindow(self, "Диспетчер задач", 550, 450, create)
        self.add_process("Диспетчер задач", app)

    def show_start_menu(self):
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="Файловый менеджер", command=self.open_file_manager)
        menu.add_command(label="Диспетчер задач", command=self.open_task_manager)
        menu.add_command(label="Калькулятор", command=self.open_calculator)
        menu.add_command(label="Блокнот", command=self.open_notepad)
        menu.add_separator()
        menu.add_command(label="Выключить систему", command=self.shutdown_system)
        
        x = self.start_btn.winfo_rootx()
        y = self.start_btn.winfo_rooty() - 150
        if x + 200 > self.root.winfo_screenwidth():
            x = self.root.winfo_screenwidth() - 210
        menu.post(x, y)

    def shutdown_system(self):
        """Диалог подтверждения выключения системы"""
        ShutdownDialog(self.root, self, self.do_shutdown)
    
    def do_shutdown(self):
        """Фактическое выключение системы"""
        self.add_log("[SYS] Система выключается...")
        self.root.quit()

    def update_tray_time(self):
        now = datetime.now().strftime("%H:%M:%S")
        today = datetime.now().strftime("%d.%m.%Y")
        self.time_label.config(text=now)
        self.date_label.config(text=today)
        self.root.after(1000, self.update_tray_time)


if __name__ == "__main__":
    MiniOS()