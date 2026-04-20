import customtkinter as ctk
from tkinter import filedialog
import os
VERSION = "1.0.0"

ctk.set_appearance_mode("dark")

class TextEditApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TextEdit")
        self.geometry("700x500")

        self.toolbar = ctk.CTkFrame(self)
        self.toolbar.pack(fill="x", padx=10, pady=5)

        ctk.CTkButton(self.toolbar, text="Open", width=100, command=self.open_file).pack(side="left", padx=5)
        ctk.CTkButton(self.toolbar, text="Save", width=100, command=self.save_file).pack(side="left", padx=5)

        self.textbox = ctk.CTkTextbox(self, font=("monospace", 14))
        self.textbox.pack(expand=True, fill="both", padx=10, pady=10)

    def open_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, 'r') as f:
                self.textbox.delete("0.0", "end")
                self.textbox.insert("0.0", f.read())

    def save_file(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, 'w') as f:
                f.write(self.textbox.get("0.0", "end"))

if __name__ == "__main__":
    app = TextEditApp()
    app.mainloop()
