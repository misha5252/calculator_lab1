import tkinter as tk
from logic import calculate
from utils import format_number


class CalculatorUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Калькулятор")

        self.entry = tk.Entry(self.root, font=("Arial", 14), width=30)
        self.entry.grid(row=0, column=0, columnspan=4, padx=5, pady=5)

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "0", ".", "=", "+"
        ]

        r = 1
        c = 0

        for b in buttons:
            tk.Button(
                self.root,
                text=b,
                width=6,
                height=2,
                command=lambda x=b: self.click(x)
            ).grid(row=r, column=c, padx=2, pady=2)

            c += 1
            if c == 4:
                c = 0
                r += 1

    def click(self, value):
        if value == "=":
            try:
                result = calculate(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(0, format_number(result))
            except:
                self.entry.delete(0, tk.END)
                self.entry.insert(0, "Ошибка")
        else:
            self.entry.insert(tk.END, value)

    def run(self):
        self.root.mainloop()
