import tkinter as tk


class Button:
    def setup_add_button(self, frame):
        '''Создать и отобразить кнопку добавления задачи.

        Args:
            self (ToDoList): Объект класса ToDoList.
            frame (tk.Frame): Контейнер поля ввода.
        '''

        add_button_image1 = self.create_image('./assets/add_button.png', 180, 60)
        add_button_image2 = self.create_image('./assets/add_button2.png', 180, 60)

        add_button = tk.Button(frame, image=add_button_image1,
                               bg=self.BG_COLOR, bd=0,
                               padx=10, command=self.add_task)

        add_button.bind('<ButtonPress-1>',
                        lambda event: event.widget.config(
                            image=add_button_image2,
                            activebackground=self.BG_COLOR))
        add_button.bind('<ButtonRelease-1>',
                        lambda event: event.widget.config(image=add_button_image1))

        add_button.pack(side='top', padx=10)

    def setup_mark_done_button(self, frame):
        '''Создать и отобразить кнопку mark_done_button.

        Args:
            self (ToDoList): Объект класса ToDoList.
            frame (tk.Frame): Контейнер с нижними кнопками.
        '''

        mark_done_button_image1 = self.create_image('./assets/mark_done_button.png', 150, 50)
        mark_done_button_image2 = self.create_image('./assets/mark_done_button2.png', 150, 50)

        mark_done_button = tk.Button(frame, image=mark_done_button_image1,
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

    def setup_delete_button(self, frame):
        '''Создать и отобразить кнопку удаления задачи.

        Args:
            self (ToDoList): Объект класса ToDoList.
            frame (tk.Frame): Контейнер с нижними кнопками.
        '''

        delete_button_image1 = self.create_image('./assets/delete_button.png', 150, 50)
        delete_button_image2 = self.create_image('./assets/delete_button2.png', 150, 50)

        delete_button = tk.Button(frame, image=delete_button_image1,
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

    def setup_clear_button(self, frame):
        '''Создать и отобразить кнопку удаления всех задач.

        Args:
            self (ToDoList): Объект класса ToDoList.
            frame (tk.Frame): Контейнер с нижними кнопками.
        '''

        clear_button_image1 = self.create_image('./assets/clear_button.png', 150, 50)
        clear_button_image2 = self.create_image('./assets/clear_button2.png', 150, 50)

        clear_button = tk.Button(frame, image=clear_button_image1,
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

    def setup_exit_button(self):
        '''Создать и отобразить кнопку выхода.

        Args:
            self (ToDoList): Объект класса ToDoList.
        '''

        exit_button_image1 = self.create_image('./assets/exit_button.png', 100, 66)
        exit_button_image2 = self.create_image('./assets/exit_button2.png', 100, 66)

        exit_button = tk.Button(self.root, image=exit_button_image1,
                                     bg=self.BG_COLOR, bd=0,
                                     padx=10, command=quit)

        exit_button.bind('<ButtonPress-1>',
                         lambda event: event.widget.config(
                             image=exit_button_image2,
                             activebackground=self.BG_COLOR))
        exit_button.bind('<ButtonRelease-1>',
                         lambda event: event.widget.config(
                             image=exit_button_image1))

        exit_button.place(x=930, y=693)