import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class SysInfoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("SysInfo")
        self.geometry("600x500")

        ctk.CTkButton(self, text="Refresh Info", command=self.refresh).pack(pady=20)
        
        self.output = ctk.CTkTextbox(self, font=("monospace", 12))
        self.output.pack(padx=20, pady=10, fill="both", expand=True)
        self.refresh()

    def refresh(self):
        self.output.delete("0.0", "end")
        res = subprocess.run(["neofetch", "--stdout"], capture_output=True, text=True)
        self.output.insert("end", res.stdout or "Error running neofetch")

if __name__ == "__main__":
    app = SysInfoApp()
    app.mainloop()
