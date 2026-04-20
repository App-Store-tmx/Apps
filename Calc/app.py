import customtkinter as ctk
VERSION = "1.0.0"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CalcApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Calc")
        self.geometry("350x500")
        self.resizable(False, False)

        self.entry = ctk.CTkEntry(self, width=310, height=70, font=ctk.CTkFont(size=32), justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, padx=20, pady=20)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        row = 1
        col = 0
        for button in buttons:
            cmd = lambda x=button: self.click(x)
            ctk.CTkButton(self, text=button, width=70, height=70, font=ctk.CTkFont(size=20), command=cmd).grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1

    def click(self, char):
        if char == '=':
            try:
                res = str(eval(self.entry.get()))
                self.entry.delete(0, "end")
                self.entry.insert(0, res)
            except:
                self.entry.delete(0, "end")
                self.entry.insert(0, "Error")
        elif char == 'C':
            self.entry.delete(0, "end")
        else:
            self.entry.insert("end", char)

if __name__ == "__main__":
    app = CalcApp()
    app.mainloop()
