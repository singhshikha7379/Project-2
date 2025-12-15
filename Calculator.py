from tkinter import *
import math

class BlackSciCalc:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("440x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#111111")

        self.exp = ""
        self.var = StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        frame = Frame(self.root, bg="#111111")
        frame.pack(fill=X, pady=10)

        Entry(
            frame,
            textvariable=self.var,
            font=("Consolas", 24),
            bg="#1e1e1e",
            fg="#00eaff",
            bd=0,
            justify=RIGHT,
            insertbackground="white"
        ).pack(fill=X, padx=20, ipady=15)

    def create_buttons(self):
        btn_frame = Frame(self.root, bg="#111111")
        btn_frame.pack(padx=10, pady=10, fill=BOTH, expand=True)

        buttons = [
            ("7","8","9","/","%"),
            ("4","5","6","*","←"),
            ("1","2","3","-","="),
            ("0",".","+","sin","cos"),
            ("tan","log","√","x²","1/x"),
            ("^","π","(",")","C")
        ]

        for r, row in enumerate(buttons):
            for c, btn in enumerate(row):
                Button(
                    btn_frame,
                    text=btn,
                    font=("Calibri",17,"bold"),
                    fg="#00eaff",
                    bg="#1a1a1a",
                    activeforeground="#00ffaa",
                    activebackground="#222222",
                    bd=2,
                    command=lambda x=btn: self.press(x)
                ).grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

        for i in range(len(buttons)):
            btn_frame.grid_rowconfigure(i, weight=1)
        for j in range(5):
            btn_frame.grid_columnconfigure(j, weight=1)

    def scientific(self, func):
        try:
            value = float(eval(self.exp))

            if func == "sin":
                result = math.sin(math.radians(value))
            elif func == "cos":
                result = math.cos(math.radians(value))
            elif func == "tan":
                result = math.tan(math.radians(value))
            elif func == "log":
                result = math.log10(value)
            elif func == "√":
                result = math.sqrt(value)
            elif func == "x²":
                result = value ** 2
            elif func == "1/x":
                result = 1 / value
            elif func == "%":
                result = value / 100

            self.exp = str(result)
            self.var.set(self.exp)

        except:
            self.var.set("Error")
            self.exp = ""

    def press(self, key):
        if key == "=":
            try:
                result = eval(self.exp.replace("^", "**"))
                self.exp = str(result)
                self.var.set(self.exp)
            except:
                self.var.set("Error")
                self.exp = ""

        elif key == "C":
            self.exp = ""
            self.var.set("")

        elif key == "←":
            self.exp = self.exp[:-1]
            self.var.set(self.exp)

        elif key in ["sin","cos","tan","log","√","x²","1/x","%"]:
            self.scientific(key)

        elif key == "π":
            self.exp += str(math.pi)
            self.var.set(self.exp)

        else:
            self.exp += key
            self.var.set(self.exp)


if __name__ == "__main__":
    root = Tk()
    BlackSciCalc(root)
    root.mainloop()
