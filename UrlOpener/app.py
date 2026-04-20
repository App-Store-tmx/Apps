import customtkinter as ctk
import subprocess
VERSION = "1.0.0"

class UrlOpenerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("UrlOpener")
        self.geometry("500x250")

        self.entry = ctk.CTkEntry(self, placeholder_text="Paste URL here...", width=400)
        self.entry.pack(pady=40)

        ctk.CTkButton(self, text="Open in Browser", command=self.open_url).pack()

    def open_url(self):
        url = self.entry.get()
        if url:
            subprocess.run(["termux-open-url", url])

if __name__ == "__main__":
    app = UrlOpenerApp()
    app.mainloop()
