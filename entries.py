"""Поля ввода названия задачи и дедлайна в главном окне приложения."""

import tkinter as tk


class Entry:
    """Создаёт и размещает поля ввода для новой задачи."""

    def setup_text_entry(self, frame):
        '''Создать и отобразить поле ввода названия задачи.

        Args:
            self (ToDoList): Объект класса ToDoList.
            frame (tk.Frame): Контейнер поля ввода.
        '''

        self.text_entry = tk.Entry(frame,
                                   font=('Helvetica', 14), 
                                   width=65,
                                   highlightthickness=3, 
                                   relief='flat',
                                   highlightbackground=self.BORDER_COLOR,
                                   bg=self.ENTRY_COLOR, 
                                   fg=self.MAIN_TEXT_COLOR,
                                   insertbackground=self.MAIN_TEXT_COLOR)
        self.text_entry.pack(side='left', padx=20, pady=0)

    def setup_deadline_entry(self):
        '''Создать и отобразить поле ввода дедлайна.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''
                
        self.deadline_entry = tk.Entry(self.root,
                                       font=('Helvetica', 14), 
                                       width=65,
                                       highlightthickness=3, 
                                       relief='flat',
                                       highlightbackground=self.BORDER_COLOR,
                                       bg=self.ENTRY_COLOR, 
                                       fg=self.MAIN_TEXT_COLOR,
                                       insertbackground=self.MAIN_TEXT_COLOR)
        self.deadline_entry.pack(anchor='nw', padx=20, pady=0)