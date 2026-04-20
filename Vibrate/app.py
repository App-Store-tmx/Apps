import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class VibrateApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Vibrate")
        self.geometry("300x250")

        self.slider = ctk.CTkSlider(self, from_=100, to=2000, number_of_steps=19)
        self.slider.pack(pady=40)
        self.label = ctk.CTkLabel(self, text="Duration: 500ms")
        self.label.pack()
        self.slider.configure(command=lambda v: self.label.configure(text=f"Duration: {int(v)}ms"))

        ctk.CTkButton(self, text="Vibrate", command=self.vibrate).pack(pady=30)

    def vibrate(self):
        subprocess.run(["termux-vibrate", "-d", str(int(self.slider.get()))])

if __name__ == "__main__":
    app = VibrateApp()
    app.mainloop()
