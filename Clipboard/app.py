import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class ClipboardApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Clipboard")
        self.geometry("500x400")

        self.text = ctk.CTkTextbox(self, height=200)
        self.text.pack(pady=20, padx=20, fill="both", expand=True)

        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(pady=20)
        ctk.CTkButton(self.btn_frame, text="Get Clipboard", command=self.get_clip).pack(side="left", padx=10)
        ctk.CTkButton(self.btn_frame, text="Set Clipboard", command=self.set_clip).pack(side="left", padx=10)

    def get_clip(self):
        res = subprocess.run(["termux-clipboard-get"], capture_output=True, text=True)
        self.text.delete("0.0", "end")
        self.text.insert("0.0", res.stdout)

    def set_clip(self):
        subprocess.run(["termux-clipboard-set", self.text.get("0.0", "end")])

if __name__ == "__main__":
    app = ClipboardApp()
    app.mainloop()
