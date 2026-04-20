import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class BatteryApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Battery")
        self.geometry("350x300")

        self.label = ctk.CTkLabel(self, text="Status", font=("bold", 24))
        self.label.pack(pady=20)

        self.info = ctk.CTkLabel(self, text="Fetching...", font=("monospace", 14))
        self.info.pack(pady=10)

        ctk.CTkButton(self, text="Refresh", command=self.refresh).pack(pady=30)
        self.refresh()

    def refresh(self):
        res = subprocess.run(["termux-battery-status"], capture_output=True, text=True)
        self.info.configure(text=res.stdout or "API Error")

if __name__ == "__main__":
    app = BatteryApp()
    app.mainloop()
