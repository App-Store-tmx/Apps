import customtkinter as ctk
from tkinter import filedialog
import subprocess
import os
VERSION = "1.9.0"

class ArchiverApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Archiver")
        self.geometry("500x400")

        self.label = ctk.CTkLabel(self, text="Select file or archive:", font=("bold", 14))
        self.label.pack(pady=10)

        self.path_entry = ctk.CTkEntry(self, width=350)
        self.path_entry.pack(pady=5)
        ctk.CTkButton(self, text="Browse", width=80, command=self.browse).pack(pady=5)

        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(pady=20)
        ctk.CTkButton(self.btn_frame, text="Extract Here", command=self.extract).pack(side="left", padx=10)
        ctk.CTkButton(self.btn_frame, text="Compress (7z)", command=self.compress).pack(side="left", padx=10)

        self.output = ctk.CTkTextbox(self, height=150)
        self.output.pack(padx=20, pady=10, fill="both", expand=True)

    def browse(self):
        path = filedialog.askopenfilename()
        if path:
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, path)

    def extract(self):
        path = self.path_entry.get()
        if path:
            res = subprocess.run(["7z", "x", path, f"-o{os.path.dirname(path)}", "-y"], capture_output=True, text=True)
            self.output.insert("end", res.stdout or res.stderr)

    def compress(self):
        path = self.path_entry.get()
        if path:
            res = subprocess.run(["7z", "a", f"{path}.7z", path], capture_output=True, text=True)
            self.output.insert("end", res.stdout or res.stderr)

if __name__ == "__main__":
    app = ArchiverApp()
    app.mainloop()
