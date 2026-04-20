import customtkinter as ctk
from tkinter import filedialog
import subprocess
VERSION = "1.0.0"

class DiskAnalyzerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("DiskAnalyzer")
        self.geometry("500x500")

        ctk.CTkButton(self, text="Scan Directory", command=self.scan).pack(pady=20)
        
        self.output = ctk.CTkTextbox(self, font=("monospace", 12))
        self.output.pack(padx=20, pady=10, fill="both", expand=True)

    def scan(self):
        path = filedialog.askdirectory()
        if path:
            self.output.delete("0.0", "end")
            self.output.insert("end", f"Scanning {path}...\n\n")
            res = subprocess.run(["du", "-sh", path], capture_output=True, text=True)
            self.output.insert("end", f"Total Size: {res.stdout.split()[0]}\n\nTop Items:\n")
            res_sub = subprocess.run(["du", "-h", "--max-depth=1", path], capture_output=True, text=True)
            self.output.insert("end", res_sub.stdout)

if __name__ == "__main__":
    app = DiskAnalyzerApp()
    app.mainloop()
