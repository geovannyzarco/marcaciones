import tkinter as tk

class MainWindow:

    def __init__(self):

        self.root = tk.Tk()

        self.root.title("Sistema de Marcaciones")
        self.root.geometry("1000x700")

    def run(self):
        self.root.mainloop()