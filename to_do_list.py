import ctypes
import sys
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

from PIL import Image, ImageTk
from pathlib import Path

import config
from hotkey import setup_hotkeys
from storage import load_tasks, save_tasks # Подключение модуля сохранения и загрузки задач
from notifications import check_deadlines # Подключение модуля уведомлений о дедлайнах


class ToDoList: # Добавлена документация класса ToDoList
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
    """

    BG_COLOR = '#02123C'
    MAIN_TEXT_COLOR = '#F3F5FF'
    BORDER_COLOR = "#888888"
    ENTRY_COLOR = "#192439"
    INFO_LABEL_COLOR = '#888888'

    def __init__(self, root):    # Добавлена документация 

        """Инициализация приложения:

        Настраивает главное окно, загружает сохраненные задачи,
        создает графический интерфейс, подключает горячие клавиши
        и запускает проверку дедлайнов.

        Args:
            root (tk.Tk): Главное окно приложения.

        Returns:
            None.
        """

        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("1024x768")
        self.root.resizable(True, True)
        self.root.configure(bg=self.BG_COLOR)

        if sys.platform == "win32":
            ToDoList.set_dark_title_bar(self.root)

        self.tasks = load_tasks() # Загрузка сохранённых задач из JSON-файла
        self.setup_ui()
        self.refresh_listbox() # Отображение загруженных задач при запуске
        setup_hotkeys(self)
        self.notified_deadlines = set() # Хранение уже показанных уведомлений
        self.root.after(500, check_deadlines, self) # Запуск автоматической проверки дедлайнов
    
    @classmethod
    def set_dark_title_bar(self, window):
        '''Сделать цвет рамки окна windows темным.

        ARGS:
            self (ToDoList): Объект класса ToDoList.
            window (Tk): Окно приложения ToDoList.

        RETURNS:
            None.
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

        Returns:
            None.
        '''
        title_label_image = self.create_image(r"./assets/To_do_list.png", 404, 101)
        title_lable = tk.Label(self.root, image=title_label_image,
                               bg=self.BG_COLOR,
                               fg=self.MAIN_TEXT_COLOR)
        title_lable.image = title_label_image
        title_lable.pack(pady=10)

        entry_text_lable = tk.Label(self.root, text='Введите название задачи:',
                                    font=('Helvetica', 14, 'bold'),
                                    bg=self.BG_COLOR, fg=self.MAIN_TEXT_COLOR)
        entry_text_lable.pack(anchor='nw', padx=20)

        input_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        input_frame.pack(anchor='nw', pady=0)

        self.text_entry = tk.Entry(input_frame,
                                   font=('Helvetica', 14), width=65,
                                   highlightthickness=3, relief='flat',
                                   highlightbackground=self.BORDER_COLOR,
                                   bg=self.ENTRY_COLOR, fg=self.MAIN_TEXT_COLOR,
                                   insertbackground=self.MAIN_TEXT_COLOR)
        self.text_entry.pack(side='left', padx=20, pady=0)

        add_button_image1 = self.create_image('./assets/add_button.png', 180, 60)
        add_button_image2 = self.create_image('./assets/add_button2.png', 180, 60)

        add_button = tk.Button(input_frame, image=add_button_image1,
                               bg=self.BG_COLOR, bd=0,
                               padx=10, command=self.add_task)

        add_button.bind('<ButtonPress-1>',
                        lambda event: event.widget.config(
                            image=add_button_image2,
                            activebackground=self.BG_COLOR))
        add_button.bind('<ButtonRelease-1>',
                        lambda event: event.widget.config(image=add_button_image1))

        add_button.pack(side='top', padx=10)

        entry_text_lable = tk.Label(
            self.root,
            text='Введите дедлайн задачи (формат: dd.mm.yyyy):',
            font=('Helvetica', 14, 'bold'),
            bg=self.BG_COLOR, fg=self.MAIN_TEXT_COLOR
        )
        entry_text_lable.pack(anchor='nw', padx=20)

        self.deadline_entry = tk.Entry(self.root,
                                       font=('Helvetica', 14), width=65,
                                       highlightthickness=3, relief='flat',
                                       highlightbackground=self.BORDER_COLOR,
                                       bg=self.ENTRY_COLOR, fg=self.MAIN_TEXT_COLOR,
                                       insertbackground=self.MAIN_TEXT_COLOR)
        self.deadline_entry.pack(anchor='nw', padx=20, pady=0)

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

        self.info_label = tk.Label(self.root, text='',
                                   font=('Helvetica', 11, 'bold'),
                                   bg=self.BG_COLOR, fg=self.INFO_LABEL_COLOR)
        self.info_label.pack(pady=5)

        button_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        button_frame.pack(pady=10)

        mark_done_button_image1 = self.create_image('./assets/mark_done_button.png', 150, 50)
        mark_done_button_image2 = self.create_image('./assets/mark_done_button2.png', 150, 50)

        mark_done_button = tk.Button(button_frame, image=mark_done_button_image1,
                                     bg=self.BG_COLOR, bd=0,
                                     padx=10, command=self.mark_done)

        mark_done_button.bind('<ButtonPress-1>',
                              lambda event: event.widget.config(
                                  image=mark_done_button_image2,
                                  activebackground=self.BG_COLOR))
        mark_done_button.bind('<ButtonRelease-1>',
                              lambda event: event.widget.config(
                                  image=mark_done_button_image1))

        mark_done_button.pack(side='left', padx=5)

        delete_button_image1 = self.create_image('./assets/delete_button.png', 150, 50)
        delete_button_image2 = self.create_image('./assets/delete_button2.png', 150, 50)

        delete_button = tk.Button(button_frame, image=delete_button_image1,
                                  bg=self.BG_COLOR, bd=0,
                                  padx=10, command=self.delete_task)

        delete_button.bind('<ButtonPress-1>',
                           lambda event: event.widget.config(
                               image=delete_button_image2,
                               activebackground=self.BG_COLOR))
        delete_button.bind('<ButtonRelease-1>',
                           lambda event: event.widget.config(
                               image=delete_button_image1))

        delete_button.pack(side='left', padx=5)

        clear_button_image1 = self.create_image('./assets/clear_button.png', 150, 50)
        clear_button_image2 = self.create_image('./assets/clear_button2.png', 150, 50)

        clear_button = tk.Button(button_frame, image=clear_button_image1,
                                 bg=self.BG_COLOR, bd=0,
                                 padx=10, command=self.clear_all)

        clear_button.bind('<ButtonPress-1>',
                          lambda event: event.widget.config(
                              image=clear_button_image2,
                              activebackground=self.BG_COLOR))
        clear_button.bind('<ButtonRelease-1>',
                          lambda event: event.widget.config(
                              image=clear_button_image1))

        clear_button.pack(side='left', padx=5)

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

        return pad2(str(dt.day)) + "." + pad2(str(dt.month)) + "." + str(dt.year)

    def refresh_listbox(self):
        '''Обновить отображение списка задач.

        Сначала убирает все задачи, затем циклом проходится по
        self.tasks и последовательно отображает каждую задачу на экран.

        Args:
            self (ToDoList): Объект класса ToDoList.

        Returns:
            None.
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

        ARGS:
            self (ToDoList): Объект класса ToDoList.
            path (str): Путь к файлу с изображением.
            x (int): Масштабирование изображения по горизонтали.
            y (int): Масштабирование изображения по вертикали.

        RETURNS:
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

        Returns:
            None.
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

        save_tasks(self.tasks) # Сохранение после добавления задачи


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

        Returns:
            None.
        '''

        index = self.get_selected_index()
        if index is None:
            return

        self.tasks[index]["Done"] = True
        save_tasks(self.tasks) # Сохранение после изменения статуса задачи
        self.info_label.config(text="Task marked as done!")
        self.refresh_listbox()

    def delete_task(self, event=None):
        '''Удалить выбранную задачу из списка.

        Удаляет задачу из self.tasks и обновляет список.

        Args:
            self (ToDoList): Объект класса ToDoList.
            event: Необязательный аргумент события.

        Returns:
            None.
        '''

        index = self.get_selected_index()
        if index is None:
            return

        removed = self.tasks.pop(index)
        save_tasks(self.tasks) # Сохранение после удаления задачи
        self.info_label.config(text=f"Deleted task: {removed['task']}")
        self.refresh_listbox()

    def clear_all(self):
        '''Очистить список всех задач.

        Если задач нет — выводит сообщение. Иначе запрашивает
        подтверждение и очищает self.tasks.

        Args:
            self (ToDoList): Объект класса ToDoList.

        Returns:
            None.
        '''

        if not self.tasks:
            self.info_label.config(text="No tasks to clear.")
            return

        if messagebox.askyesno("Clear All",
                               "Are you sure you want to delete all tasks?"):
            self.tasks.clear()
            save_tasks(self.tasks) # Сохранение после очистки списка задач
            self.refresh_listbox()
            self.info_label.config(text="All tasks cleared!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoList(root)
    root.mainloop()