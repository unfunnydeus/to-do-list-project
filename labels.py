"""Заголовок приложения, подписи к полям ввода и сообщения о действиях."""

import tkinter as tk


class Label:
    """Отображает название приложения, подписи к полям ввода и сообщения."""

    def setup_title_label(self):
        '''Создать и отобразить название приложения.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''
                
        title_label_image = self.create_image(self.paths[10], 404, 101)
        title_lable = tk.Label(self.root, 
                               image=title_label_image,
                               bg=self.BG_COLOR,
                               fg=self.MAIN_TEXT_COLOR)
        title_lable.image = title_label_image
        title_lable.pack(pady=10)

    def setup_entry_text_label(self):
        '''Создать и отобразить текст для поля ввода задач.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''
                
        entry_text_lable = tk.Label(self.root, 
                                    text='Введите название задачи:',
                                    font=('Helvetica', 14, 'bold'),
                                    bg=self.BG_COLOR, 
                                    fg=self.MAIN_TEXT_COLOR)
        entry_text_lable.pack(anchor='nw', padx=20)

    def setup_deadline_text_label(self):
        '''Создать и отобразить текст для поля ввода дедлайна.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''
                
        deadline_text_lable = tk.Label(
            self.root,
            text='Введите дедлайн задачи (формат: dd.mm.yyyy):',
            font=('Helvetica', 14, 'bold'),
            bg=self.BG_COLOR, fg=self.MAIN_TEXT_COLOR
        )
        deadline_text_lable.pack(anchor='nw', padx=20)

    def setup_info_label(self):
        '''Создать и отобразить текст с информацией о последнем действии.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        self.info_label = tk.Label(self.root, text='',
                                   font=('Helvetica', 11, 'bold'),
                                   bg=self.BG_COLOR, 
                                   fg=self.INFO_LABEL_COLOR)
        self.info_label.pack(pady=5)