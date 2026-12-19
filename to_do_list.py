"""Главное окно и запуск приложения To-Do List.

Класс ToDoList управляет списком задач и проверяет введённые даты.
При запуске модуля как программы создаётся окно Tkinter, загружаются
сохранённые задачи и запускается цикл обработки событий.
"""

import ctypes
import json
import sys
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox

from PIL import Image, ImageTk

from hotkey import setup_hotkeys
from storage import load_tasks, save_tasks
from notifications import check_deadlines
from buttons import Button
from labels import Label
from entries import Entry


class ToDoList(Button, Label, Entry):
    """Приложение для задач и дедлайнов:

    Позволяет создавать, удалять и отмечать задачи
    выполненными, устанавливать дедлайны и получать
    уведомления о сроках выполнения.

    Attributes:
        BG_COLOR (str): Цвет фона приложения.
        MAIN_TEXT_COLOR (str): Основной цвет текста.
        BORDER_COLOR (str): Цвет границ элементов.
        ENTRY_COLOR (str): Цвет фона полей ввода.
        INFO_LABEL_COLOR (str): Цвет информационных сообщений.
        root (tk.Tk): Главное окно приложения.
        tasks (list[dict]): Список задач.
        text_entry (tk.Entry): Поле ввода названия задачи.
        deadline_entry (tk.Entry): Поле ввода дедлайна.
        task_listbox (tk.Listbox): Список отображаемых задач.
        info_label (tk.Label): Поле информационных сообщений.
        notified_deadlines (set): Множество показанных уведомлений.
        paths (list): Список всех путей, которые использует приложение.
    """

    BG_COLOR = '#02123C'
    MAIN_TEXT_COLOR = '#F3F5FF'
    BORDER_COLOR = "#888888"
    ENTRY_COLOR = "#192439"
    INFO_LABEL_COLOR = '#888888'

    def __init__(self, root):

        """Инициализация приложения:

        Настраивает главное окно, загружает сохраненные задачи,
        создает графический интерфейс, подключает горячие клавиши
        и запускает проверку дедлайнов.

        Args:
            root (tk.Tk): Главное окно приложения.
        """

        self.paths = [
            r'./assets/add_button.png',
            r'./assets/add_button2.png',
            r'./assets/clear_button.png',
            r'./assets/clear_button2.png',
            r'./assets/delete_button.png',
            r'./assets/delete_button2.png',
            r'./assets/exit_button.png',
            r'./assets/exit_button2.png',
            r'./assets/mark_done_button.png',
            r'./assets/mark_done_button2.png',
            r'./assets/To_do_list.png'
        ]

        self.check_assets()

        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("1024x768")
        self.root.resizable(True, True)
        self.root.configure(bg=self.BG_COLOR)

        if sys.platform == "win32":
            self.set_dark_title_bar(self.root)

        self.tasks = load_tasks()
        self.setup_ui()
        self.refresh_listbox()
        setup_hotkeys(self)
        self.notified_deadlines = set()
        self.root.after(500, check_deadlines, self)
    
    def set_dark_title_bar(self, window):
        '''Сделать цвет рамки окна windows темным.

        Args:
            self (ToDoList): Объект класса ToDoList.
            window (Tk): Окно приложения ToDoList.
        '''

        window.update()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())

        value = ctypes.c_int(1)
        DWMWA_USE_IMMERSIVE_DARK_MODE = 20

        res = ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd,
            DWMWA_USE_IMMERSIVE_DARK_MODE,
            ctypes.byref(value),
            ctypes.sizeof(value)
        )

        if res != 0:
            ctypes.windll.dwmapi.DwmSetWindowAttribute(
                hwnd, 19,
                ctypes.byref(value),
                ctypes.sizeof(value)
            )

    def setup_ui(self):
        '''Создать графический интерфейс.

        Последовательно создает и отображает на экране:
        название приложения, окно ввода названия задачи,
        окно ввода дедлайна задачи и кнопки создания
        задачи, удаления и тд.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        folder = Path(__file__).resolve().parent
        use_images = all((folder / path).is_file() for path in self.paths)
        if use_images:
            self.setup_title_label()
        else:
            tk.Label(self.root, text="To-Do List", font=("Helvetica", 24),
                     bg=self.BG_COLOR, fg=self.MAIN_TEXT_COLOR).pack(pady=20)

        self.setup_entry_text_label()

        input_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        input_frame.pack(anchor='nw', pady=0)

        self.setup_text_entry(input_frame)
        if use_images:
            self.setup_add_button(input_frame)
        else:
            tk.Button(input_frame, text="Добавить", command=self.add_task).pack(side="left")

        self.setup_deadline_text_label()
        self.setup_deadline_entry()

        list_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        list_frame.pack(padx=20, pady=10, fill='both', expand=True)

        self.task_listbox = tk.Listbox(list_frame, font=('Helvetica', 14, 'bold'),
                                       width=45, height=10, activestyle='none',
                                       bg=self.ENTRY_COLOR, fg=self.MAIN_TEXT_COLOR,
                                       highlightthickness=3, relief='flat',
                                       highlightbackground=self.BORDER_COLOR)
        self.task_listbox.pack(side='left', fill='both', expand=True)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side='right', padx=5, fill='y')

        self.task_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.task_listbox.yview)

        self.setup_info_label()

        button_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        button_frame.pack(pady=10)

        if not use_images:
            tk.Button(button_frame, text="Выполнено", command=self.mark_done).pack(side="left")
            tk.Button(button_frame, text="Удалить", command=self.delete_task).pack(side="left")
            tk.Button(button_frame, text="Очистить", command=self.clear_all).pack(side="left")
            tk.Button(button_frame, text="Выход", command=self.root.destroy).pack(side="left")
            return

        self.setup_mark_done_button(button_frame)
        self.setup_delete_button(button_frame)
        self.setup_clear_button(button_frame)
        self.setup_exit_button()

    def parse_deadline(self, raw_text):
        '''Преобразует строку с датой в формат dd.mm.yyyy.

        Поддерживает форматы: dd.mm.yyyy, d.m.yy, dd/mm/yyyy, d/m/yy,
        yyyy-mm-dd. Если строка пустая — возвращает None.
        При неверном формате показывает messagebox и возвращает False.

        Args:
            self (ToDoList): Объект класса ToDoList.
            raw_text (str): Строка, введённая пользователем.

        Returns:
            str | None | bool: Дата в формате dd.mm.yyyy, None (если пусто)
            или False (если формат неверный).
        '''

        text = raw_text.strip()
        if not text:
            return None

        normalized = text.replace('/', '.').replace('-', '.')

        parts = normalized.split('.')
        if len(parts) != 3:
            messagebox.showerror("Ошибка даты",
                                 "Неверный формат даты. Используйте dd.mm.yyyy")
            return False

        if len(parts[0]) == 4:
            year_str, month_str, day_str = parts[0], parts[1], parts[2]
        else:
            day_str, month_str, year_str = parts[0], parts[1], parts[2]

        for p in (day_str, month_str, year_str):
            if not p.isdigit():
                messagebox.showerror("Ошибка даты",
                                     "Дата должна содержать только цифры и разделители")
                return False

        def pad2(s):
            if len(s) == 1:
                return "0" + s
            return s

        day_str = pad2(day_str)
        month_str = pad2(month_str)

        if len(year_str) == 2:
            year_str = "20" + year_str
        elif len(year_str) != 4:
            messagebox.showerror("Ошибка даты",
                                 "Год должен быть из 2 или 4 цифр")
            return False

        try:
            dt = datetime(int(year_str), int(month_str), int(day_str))
        except ValueError:
            messagebox.showerror("Ошибка даты",
                                 "Такой даты не существует")
            return False

        return f"{dt.day:02d}.{dt.month:02d}.{dt.year:04d}"

    def refresh_listbox(self):
        '''Обновить отображение списка задач.

        Сначала убирает все задачи, затем циклом проходится по
        self.tasks и последовательно отображает каждую задачу на экран.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        self.task_listbox.delete(0, tk.END)
        for index, task in enumerate(self.tasks, start=1):
            deadline = ''
            if 'deadline' in task and task['deadline'] is not None:
                deadline = '[до ' + task['deadline'] + ']'

            status = "✅" if task["Done"] else "❌"
            display_text = f"{index}.{task['task']} [{status}] {deadline}"
            self.task_listbox.insert(tk.END, display_text)

    def create_image(self, path, x=None, y=None):
        '''Создать объект с изображением.

        Args:
            self (ToDoList): Объект класса ToDoList.
            path (str): Путь к файлу с изображением.
            x (int): Масштабирование изображения по горизонтали.
            y (int): Масштабирование изображения по вертикали.

        Returns:
            PhotoImage: Объект с изображением.
        '''

        image = Image.open(Path(__file__).resolve().parent / path)

        if x is not None and y is not None:
            image = image.resize((x, y))

        tk_image = ImageTk.PhotoImage(image)

        return tk_image

    def add_task(self, event=None):
        '''Добавить новую задачу в список.

        Считывает текст задачи и дедлайн, проверяет дату,
        сохраняет задачу в self.tasks и обновляет список.

        Args:
            self (ToDoList): Объект класса ToDoList.
            event: Необязательный аргумент события.
        '''

        task_text = self.text_entry.get().strip()
        if not task_text:
            self.info_label.config(text="")
            return

        deadline_raw = self.deadline_entry.get()
        deadline = self.parse_deadline(deadline_raw)

        if deadline is False:
            return

        self.tasks.append({
            "task": task_text,
            "Done": False,
            "deadline": deadline
        })

        save_tasks(self.tasks)


        self.text_entry.delete(0, tk.END)
        self.deadline_entry.delete(0, tk.END)
        self.info_label.config(text=f"Task '{task_text}' added")
        self.refresh_listbox()

    def get_selected_index(self):
        '''Получить индекс выбранной задачи в списке.

        Если задача не выбрана — показывает messagebox и возвращает None.

        Args:
            self (ToDoList): Объект класса ToDoList.

        Returns:
            int | None: Индекс выбранной задачи или None.
        '''

        selection = self.task_listbox.curselection()
        if not selection:
            messagebox.showinfo("No Selection", "Please select a task first.")
            return None
        return selection[0]

    def mark_done(self, event=None):
        '''Отметить выбранную задачу как выполненную.

        Меняет флаг Done на True у выбранной задачи,
        обновляет список и выводит информационное сообщение.

        Args:
            self (ToDoList): Объект класса ToDoList.
            event: Необязательный аргумент события.
        '''

        index = self.get_selected_index()
        if index is None:
            return

        self.tasks[index]["Done"] = True
        save_tasks(self.tasks)
        self.info_label.config(text="Task marked as done!")
        self.refresh_listbox()

    def delete_task(self, event=None):
        '''Удалить выбранную задачу из списка.

        Удаляет задачу из self.tasks и обновляет список.

        Args:
            self (ToDoList): Объект класса ToDoList.
            event: Необязательный аргумент события.
        '''

        index = self.get_selected_index()
        if index is None:
            return

        removed = self.tasks.pop(index)
        save_tasks(self.tasks) 
        self.info_label.config(text=f"Deleted task: {removed['task']}")
        self.refresh_listbox()

    def clear_all(self):
        '''Очистить список всех задач.

        Если задач нет — выводит сообщение. Иначе запрашивает
        подтверждение и очищает self.tasks.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        if not self.tasks:
            self.info_label.config(text="No tasks to clear.")
            return

        if messagebox.askyesno("Clear All",
                               "Are you sure you want to delete all tasks?"):
            self.tasks.clear()
            save_tasks(self.tasks)
            self.refresh_listbox()
            self.info_label.config(text="All tasks cleared!")

    def check_assets(self):
        '''Проверить наличие папки assets и необходимых изображений.

        Проверяет существование папки assets в каталоге проекта
        и всех изображений, пути к которым хранятся в self.paths.
        Если папка или отдельные изображения отсутствуют,
        запрашивает у пользователя новые пути через консоль.
        Обновляет self.paths, сохраняя абсолютные пути к файлам.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        project_dir = Path(__file__).resolve().parent
        assets_dir = project_dir / "assets"

        
        if not assets_dir.is_dir():
            while True:
                print(f"Папка assets не найдена: {assets_dir}")

                try:
                    entered_path = input(
                        "Введите полный путь к папке assets: "
                    ).strip().strip('"')
                except (EOFError, OSError):
                    return

                if not entered_path:
                    print("Путь не может быть пустым.")
                    continue

                candidate = Path(entered_path).expanduser()

                if candidate.is_dir():
                    assets_dir = candidate.resolve()
                    break

                print("Указанная папка не существует. Попробуйте ещё раз.")

        
        self.paths = [
            str((assets_dir / Path(path).name).resolve())
            for path in self.paths
        ]

        
        for index, image_path in enumerate(self.paths):

            if Path(image_path).is_file():
                continue

            while True:
                print(f"Файл не найден: {image_path}")

                try:
                    entered_path = input(
                        f"Введите новый путь к файлу "
                        f"{Path(image_path).name}: "
                    ).strip().strip('"')
                except (EOFError, OSError):
                    return

                if not entered_path:
                    print("Путь не может быть пустым.")
                    continue

                candidate = Path(entered_path).expanduser()

                if candidate.is_file():
                    self.paths[index] = str(candidate.resolve())
                    break

                print("Файл не найден. Попробуйте ещё раз.")


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = ToDoList(root)
    except (OSError, json.JSONDecodeError) as error:
        root.withdraw()
        messagebox.showerror("Не удалось запустить To-Do List", str(error), parent=root)
        root.destroy()
        raise SystemExit(1) from error
    root.mainloop()
