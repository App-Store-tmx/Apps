import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class WifiApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Wifi")
        self.geometry("400x300")

        self.label = ctk.CTkLabel(self, text="Connection Info", font=("bold", 18))
        self.label.pack(pady=20)

        self.info = ctk.CTkLabel(self, text="Fetching...", justify="left")
        self.info.pack(pady=20)

        ctk.CTkButton(self, text="Refresh", command=self.refresh).pack(pady=20)
        self.refresh()

    def refresh(self):
        try:
            res = subprocess.run(["termux-wifi-connectioninfo"], capture_output=True, text=True)
            self.info.configure(text=res.stdout)
        except:
            self.info.configure(text="Termux API not found.")

if __name__ == "__main__":
    app = WifiApp()
    app.mainloop()
