import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class TorchApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Torch")
        self.geometry("300x250")

        self.state = False
        self.btn = ctk.CTkButton(self, text="Turn ON", height=100, font=("bold", 20), command=self.toggle)
        self.btn.pack(expand=True, padx=40, pady=40)

    def toggle(self):
        self.state = not self.state
        subprocess.run(["termux-torch", "on" if self.state else "off"])
        self.btn.configure(text="Turn OFF" if self.state else "Turn ON", fg_color="orange" if self.state else ["#3a7ebf", "#1f538d"])

if __name__ == "__main__":
    app = TorchApp()
    app.mainloop()
